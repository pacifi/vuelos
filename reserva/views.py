from rest_framework import generics, filters
from .models import Vuelo, Equipaje, Reserva
from .serializers import VueloSerializer, EquipajeSerializer, ReservaReadSerializer, ReservaWriteSerializer


class VueloListView(generics.ListAPIView):
    queryset = Vuelo.objects.all()
    serializer_class = VueloSerializer
    filter_backends = [filters.OrderingFilter]
    ordering_fields = ['numero', 'fecha_salida']
    ordering = ['numero']

    def get_queryset(self):
        qs = super().get_queryset()
        order = self.request.query_params.get('order')
        if order == 'fecha':
            return qs.order_by('fecha_salida')
        if order == 'numero':
            return qs.order_by('numero')
        return qs


class EquipajeListView(generics.ListAPIView):
    queryset = Equipaje.objects.all()
    serializer_class = EquipajeSerializer


class ReservaListCreateView(generics.ListCreateAPIView):
    queryset = Reserva.objects.all().select_related('vuelo').prefetch_related('pasajeros__equipaje__equipaje')

    def get_serializer_class(self):
        if self.request.method == 'POST':
            return ReservaWriteSerializer
        return ReservaReadSerializer


class ReservaBuscarView(generics.RetrieveAPIView):
    serializer_class = ReservaReadSerializer

    def get_object(self):
        documento = self.request.query_params.get('documento')
        numero_vuelo = self.request.query_params.get('numero_vuelo')

        reserva = Reserva.objects.filter(
            vuelo__numero=numero_vuelo,
            pasajeros__documento=documento
        ).select_related('vuelo').prefetch_related(
            'pasajeros__equipaje__equipaje'
        ).first()

        if reserva is None:
            from rest_framework.exceptions import NotFound
            raise NotFound(detail="No se encontró la reserva")

        return reserva

class ReservaBuscarPostView(generics.RetrieveAPIView):
    serializer_class = ReservaReadSerializer

    def post(self, request, *args, **kwargs):
        documento = request.data.get('documento')
        numero_vuelo = request.data.get('numero_vuelo')

        reserva = Reserva.objects.filter(
            vuelo__numero=numero_vuelo,
            pasajeros__documento=documento
        ).select_related('vuelo').prefetch_related(
            'pasajeros__equipaje__equipaje'
        ).first()

        if reserva is None:
            from rest_framework.exceptions import NotFound
            raise NotFound(detail="No se encontró la reserva")

        serializer = self.get_serializer(reserva)
        return Response(serializer.data)
