from django.contrib import admin
from .models import Vuelo, Equipaje, Reserva, Pasajero, PasajeroEquipaje


@admin.register(Vuelo)
class VueloAdmin(admin.ModelAdmin):
    list_display = ['numero', 'origen', 'destino', 'fecha_salida', 'fecha_llegada', 'precio']


@admin.register(Equipaje)
class EquipajeAdmin(admin.ModelAdmin):
    list_display = ['tamano', 'costo']


class PasajeroInline(admin.TabularInline):
    model = Pasajero
    extra = 0


@admin.register(Reserva)
class ReservaAdmin(admin.ModelAdmin):
    list_display = ['id', 'vuelo', 'total', 'creado']
    inlines = [PasajeroInline]


@admin.register(Pasajero)
class PasajeroAdmin(admin.ModelAdmin):
    list_display = ['nombre', 'documento', 'reserva']


@admin.register(PasajeroEquipaje)
class PasajeroEquipajeAdmin(admin.ModelAdmin):
    list_display = ['pasajero', 'equipaje', 'cantidad']