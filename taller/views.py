
from rest_framework import viewsets, serializers
from django.db.models.deletion import ProtectedError

from .models import Cliente, CategoriaServicio, Vehiculo, OrdenTrabajo
from .serializers import (
    ClienteSerializer,
    CategoriaServicioSerializer,
    VehiculoSerializer,
    OrdenTrabajoSerializer
)


class CRUDViewSet(viewsets.ModelViewSet):

    def perform_destroy(self, instance):
        try:
            instance.delete()
        except ProtectedError:
            raise serializers.ValidationError({
                'error': 'No se puede eliminar porque existen registros relacionados.'
            })


class ClienteViewSet(CRUDViewSet):

    queryset = Cliente.objects.all().order_by('id')
    serializer_class = ClienteSerializer


class CategoriaServicioViewSet(CRUDViewSet):

    queryset = CategoriaServicio.objects.all().order_by('id')
    serializer_class = CategoriaServicioSerializer

    def get_queryset(self):

        queryset = super().get_queryset()
        activa = self.request.query_params.get('activa')

        if activa is not None:

            if activa.lower() == 'true':
                queryset = queryset.filter(activa=True)

            elif activa.lower() == 'false':
                queryset = queryset.filter(activa=False)

            else:
                raise serializers.ValidationError({
                    'activa': 'Debe utilizar true o false.'
                })

        return queryset


class VehiculoViewSet(CRUDViewSet):

    queryset = Vehiculo.objects.select_related(
        'propietario'
    ).order_by('id')

    serializer_class = VehiculoSerializer


class OrdenTrabajoViewSet(CRUDViewSet):

    queryset = OrdenTrabajo.objects.select_related(
        'vehiculo', 'categoria'
    ).order_by('id')

    serializer_class = OrdenTrabajoSerializer
