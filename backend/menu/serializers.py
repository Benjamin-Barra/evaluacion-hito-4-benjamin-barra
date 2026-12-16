from rest_framework import serializers

from .models import CategoriaMenu, InfoRestaurante, Plato

class CategoriaMenuSerializer(serializers.ModelSerializer):
    class Meta:
        model = CategoriaMenu
        fields = ['id', 'nombre', 'icono', 'orden', 'activa']
        
class PlatoSerializer(serializers.ModelSerializer):
    categoria_nombre = serializers.ReadOnlyField(source='categoria.nombre')

    class Meta:
        model = Plato
        fields = [
            'id', 'codigo', 'nombre', 'descripcion', 'precio', 'imagen',
            'disponible', 'es_vegano', 'categoria', 'categoria_nombre',
        ]
        
    def validate_precio(self, precio):
        if precio <= 0:
            raise serializers.ValidationError('El precio debe ser mayor a cero')
        return precio
    
    def validate_codigo(self, codigo):
        if codigo.upper().endswitch('-TST'):
            raise serializers.ValidationError('Codigo reservado para pruebas internas')
        return codigo
        
class InfoRestauranteSerializer(serializers.ModelSerializer):
    class Meta:
        model = InfoRestaurante
        fields = [
            'id', 'nombre_fantasia', 'direccion', 'telefono_reservas',
            'horario_atencion','logo','abierto_ahora'
        ]