from django.contrib import admin

from .models import CategoriaMenu, InfoRestaurante, Plato


@admin.register(CategoriaMenu)
class CategoriaMenuAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'icono', 'orden', 'activa')
    list_editable = ('orden', 'activa')


@admin.register(Plato)
class PlatoAdmin(admin.ModelAdmin):
    list_display = ('codigo', 'nombre', 'categoria', 'precio', 'disponible', 'es_vegano')
    list_filter = ('categoria', 'disponible', 'es_vegano')
    search_fields = ('codigo', 'nombre')


@admin.register(InfoRestaurante)
class InfoRestauranteAdmin(admin.ModelAdmin):
    list_display = ('nombre_fantasia', 'telefono_reservas', 'abierto_ahora')