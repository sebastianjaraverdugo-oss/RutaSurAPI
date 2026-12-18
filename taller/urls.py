from rest_framework.routers import SimpleRouter

from .views import (
    ClienteViewSet,
    CategoriaServicioViewSet,
    VehiculoViewSet,
    OrdenTrabajoViewSet
)

router = SimpleRouter()

router.register('clientes', ClienteViewSet, basename='clientes')
router.register('categorias', CategoriaServicioViewSet, basename='categorias')
router.register('vehiculos', VehiculoViewSet, basename='vehiculos')
router.register('ordenes', OrdenTrabajoViewSet, basename='ordenes')

urlpatterns = router.urls