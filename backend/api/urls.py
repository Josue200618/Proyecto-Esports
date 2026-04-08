from django.urls import path, include
from rest_framework.routers import DefaultRouter 
from .views import PlataformaViewSet, JuegoViewSet, EquipoViewSet

router = DefaultRouter()
router.register(r'plataformas', PlataformaViewSet)
router.register(r'juegos', JuegoViewSet)
router.register(r'equipos', EquipoViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
