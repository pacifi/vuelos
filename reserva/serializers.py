from rest_framework import serializers
from .models import Vuelo, Equipaje, Reserva, Pasajero, PasajeroEquipaje


class VueloSerializer(serializers.ModelSerializer):
    class Meta:
        model = Vuelo
        fields = ['id', 'numero', 'origen', 'destino', 'fecha_salida', 'fecha_llegada', 'precio']


class EquipajeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Equipaje
        fields = ['id', 'tamano', 'costo']


# ---- Lectura (boleta expandida) ----

class PasajeroEquipajeReadSerializer(serializers.ModelSerializer):
    equipaje = EquipajeSerializer()
    subtotal = serializers.SerializerMethodField()

    class Meta:
        model = PasajeroEquipaje
        fields = ['id', 'equipaje', 'cantidad', 'subtotal']

    def get_subtotal(self, obj):
        return obj.equipaje.costo * obj.cantidad


class PasajeroReadSerializer(serializers.ModelSerializer):
    equipaje = PasajeroEquipajeReadSerializer(many=True)

    class Meta:
        model = Pasajero
        fields = ['id', 'nombre', 'documento', 'equipaje']


class ReservaReadSerializer(serializers.ModelSerializer):
    vuelo = VueloSerializer()
    pasajeros = PasajeroReadSerializer(many=True)

    class Meta:
        model = Reserva
        fields = ['id', 'vuelo', 'total', 'creado', 'pasajeros']


# ---- Escritura (payload anidado de 3 niveles) ----

class PasajeroEquipajeWriteSerializer(serializers.Serializer):
    equipaje = serializers.PrimaryKeyRelatedField(queryset=Equipaje.objects.all())
    cantidad = serializers.IntegerField(min_value=1)


class PasajeroWriteSerializer(serializers.Serializer):
    nombre = serializers.CharField(max_length=150)
    documento = serializers.CharField(max_length=20)
    equipaje = PasajeroEquipajeWriteSerializer(many=True, required=False, default=list)


class ReservaWriteSerializer(serializers.Serializer):
    vuelo = serializers.PrimaryKeyRelatedField(queryset=Vuelo.objects.all())
    pasajeros = PasajeroWriteSerializer(many=True)

    def validate_pasajeros(self, value):
        if not value:
            raise serializers.ValidationError("Debe registrar al menos un pasajero.")
        return value

    def create(self, validated_data):
        vuelo = validated_data['vuelo']
        pasajeros_data = validated_data['pasajeros']

        reserva = Reserva.objects.create(vuelo=vuelo, total=0)

        total = vuelo.precio * len(pasajeros_data)

        for pasajero_data in pasajeros_data:
            equipaje_data = pasajero_data.pop('equipaje', [])
            pasajero = Pasajero.objects.create(reserva=reserva, **pasajero_data)

            for item in equipaje_data:
                equipaje = item['equipaje']
                cantidad = item['cantidad']
                PasajeroEquipaje.objects.create(
                    pasajero=pasajero, equipaje=equipaje, cantidad=cantidad
                )
                total += equipaje.costo * cantidad

        reserva.total = total
        reserva.save()
        return reserva

    def to_representation(self, instance):
        return ReservaReadSerializer(instance).data

class ReservaBuscarSerializer(serializers.Serializer):
    documento = serializers.CharField(max_length=20)
    numero_vuelo = serializers.CharField(max_length=10)