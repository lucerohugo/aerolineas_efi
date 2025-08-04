from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .models import Usuario, Avion, Vuelo, Pasajero, Reserva, Asiento, Boleto

@admin.register(Usuario)
class UsuarioAdmin(BaseUserAdmin):
    list_display = ('username', 'email', 'rol', 'is_staff', 'is_active')
    list_filter = ('rol', 'is_staff', 'is_active')
    search_fields = ('username', 'email', 'rol')
    ordering = ('username',)

@admin.register(Avion)
class AvionAdmin(admin.ModelAdmin):
    list_display = ('modelo', 'capacidad', 'filas', 'columnas')
    search_fields = ('modelo',)
    list_filter = ('capacidad',)

@admin.register(Vuelo)
class VueloAdmin(admin.ModelAdmin):
    list_display = ('origen', 'destino', 'fecha_salida', 'fecha_llegada', 'duracion', 'estado', 'precio_base', 'avion')
    search_fields = ('origen', 'destino', 'estado')
    list_filter = ('origen', 'destino', 'fecha_salida', 'estado')

@admin.register(Pasajero)
class PasajeroAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'documento', 'email', 'telefono', 'fecha_nacimiento', 'tipo_documento')
    search_fields = ('nombre', 'documento', 'email', 'telefono')
    list_filter = ('tipo_documento',)

@admin.register(Reserva)
class ReservaAdmin(admin.ModelAdmin):
    list_display = ('vuelo', 'pasajero', 'asiento', 'estado', 'fecha_reserva', 'precio', 'codigo_reserva')
    search_fields = ('codigo_reserva', 'estado')
    list_filter = ('estado', 'fecha_reserva')

@admin.register(Asiento)
class AsientoAdmin(admin.ModelAdmin):
    list_display = ('avion', 'numero', 'fila', 'columna', 'tipo', 'estado')
    search_fields = ('numero', 'tipo', 'estado')
    list_filter = ('tipo', 'estado')

@admin.register(Boleto)
class BoletoAdmin(admin.ModelAdmin):
    list_display = ('reserva', 'codigo_barra', 'fecha_emision', 'estado')
    search_fields = ('codigo_barra', 'estado')
    list_filter = ('estado', 'fecha_emision')
