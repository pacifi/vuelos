from django.urls import path
from .views import VueloListView, EquipajeListView, ReservaListCreateView, ReservaBuscarView, ReservaBuscarPostView

urlpatterns = [
    path('vuelos/', VueloListView.as_view(), name='vuelo-list'),
    path('equipajes/', EquipajeListView.as_view(), name='equipaje-list'),
    path('reservas/', ReservaListCreateView.as_view(), name='reserva-list-create'),
    path('reservas/buscar/', ReservaBuscarView.as_view(), name='reserva-buscar'),
    path('reservas/buscar-post/', ReservaBuscarPostView.as_view(), name='reserva-buscar-post'),

]
