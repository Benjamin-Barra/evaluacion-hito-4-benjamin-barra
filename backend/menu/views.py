from rest_framework import viewsets
from rest_framework.permissions import AllowAny, IsAuthenticatedOrReadOnly
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import CategoriaMenu, InfoRestaurante, Plato
from .serializers import CategoriaMenuSerializer, InfoRestauranteSerializer, PlatoSerializer

# Create your views here.


class CategoriaMenuViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = CategoriaMenu.objects.filter(activa=True)
    serializer_class = CategoriaMenuSerializer
    permission_classes = [AllowAny]
    
class PlatoViewSet(viewsets.ModelViewSet):
    queryset = Plato.objects.all()
    serializer_class = PlatoSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]
    
class InfoRestauranteView(APIView):
    permission_classes = [AllowAny]
    
    def get(self, request):
        restaurante = InfoRestaurante.objects.first()
        if restaurante is None:
            return Response({'detail': 'No hay restaurante configurado'}, status=404)
        serializer = InfoRestauranteSerializer(restaurante, context={'request': request})
        return Response(serializer.data)