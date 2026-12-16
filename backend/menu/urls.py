from django.urls import path
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

from .views import CategoriaMenuViewSet,PlatoViewSet, InfoRestauranteView


app_name = "menu"

urlpatterns = [
    path("token/", TokenObtainPairView.as_view(), name="token_obtain_pair"),
    path("token/refresh/", TokenRefreshView.as_view(), name="token_refresh"),
    path("restaurante/", InfoRestauranteView.as_view(), name="restaurante"),
    path("categorias/", CategoriaMenuViewSet.as_view({"get": "list"}), name="categorias"),
    path("platos/", PlatoViewSet.as_view({
        "get": "list",
        "post": "create",
    }), name="platos"),
    path("platos/<int:pk>/", PlatoViewSet.as_view({
        "get": "retrieve",
        "patch": "partial_update",
        "delete": "destroy",
    }), name="plato_detalle"),
    
]