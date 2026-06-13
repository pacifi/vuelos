from django.db import models


class Vuelo(models.Model):
    numero = models.CharField(max_length=10, unique=True)
    origen = models.CharField(max_length=100)
    destino = models.CharField(max_length=100)
    fecha_salida = models.DateTimeField()
    fecha_llegada = models.DateTimeField()
    precio = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return f"{self.numero} {self.origen}-{self.destino}"


class Equipaje(models.Model):
    tamano = models.CharField(max_length=50)
    costo = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return f"{self.tamano} (S/ {self.costo})"


class Reserva(models.Model):
    vuelo = models.ForeignKey(Vuelo, on_delete=models.PROTECT, related_name='reservas')
    total = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    creado = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Reserva #{self.id} - {self.vuelo.numero}"


class Pasajero(models.Model):
    reserva = models.ForeignKey(Reserva, on_delete=models.CASCADE, related_name='pasajeros')
    nombre = models.CharField(max_length=150)
    documento = models.CharField(max_length=20)

    def __str__(self):
        return self.nombre


class PasajeroEquipaje(models.Model):
    pasajero = models.ForeignKey(Pasajero, on_delete=models.CASCADE, related_name='equipaje')
    equipaje = models.ForeignKey(Equipaje, on_delete=models.PROTECT)
    cantidad = models.PositiveIntegerField(default=1)

    def __str__(self):
        return f"{self.pasajero.nombre} - {self.equipaje.tamano} x{self.cantidad}"