
import re
from rest_framework import serializers
from .models import Cliente, CategoriaServicio, Vehiculo, OrdenTrabajo


class ClienteSerializer(serializers.ModelSerializer):

    rut = serializers.CharField(
        max_length=12,
        trim_whitespace=False
    )

    class Meta:
        model = Cliente
        fields = '__all__'

    def validate_rut(self, value):
        value = value.upper().replace('.', '')

        if not re.fullmatch(r'[0-9]{7,8}-[0-9K]', value):
            raise serializers.ValidationError(
                "El RUT debe tener un formato válido, sin espacios y con guion."
            )

        clientes = Cliente.objects.filter(rut=value)

        if self.instance:
            clientes = clientes.exclude(pk=self.instance.pk)

        if clientes.exists():
            raise serializers.ValidationError(
                "Este RUT ya está registrado."
            )

        return value


class CategoriaServicioSerializer(serializers.ModelSerializer):

    class Meta:
        model = CategoriaServicio
        fields = '__all__'


class VehiculoSerializer(serializers.ModelSerializer):

    patente = serializers.CharField(max_length=10)

    propietario_nombre = serializers.CharField(
        source='propietario.nombre',
        read_only=True
    )

    class Meta:
        model = Vehiculo
        fields = '__all__'

    def validate_anio(self, value):

        if value < 1960 or value > 2027:
            raise serializers.ValidationError(
                "El año debe estar entre 1960 y 2027."
            )

        return value

    def validate_patente(self, value):

        value = value.upper()

        if not re.fullmatch(r'[A-Z0-9]{6,10}', value):
            raise serializers.ValidationError(
                "La patente debe contener entre 6 y 10 caracteres alfanuméricos."
            )

        vehiculos = Vehiculo.objects.filter(patente=value)

        if self.instance:
            vehiculos = vehiculos.exclude(pk=self.instance.pk)

        if vehiculos.exists():
            raise serializers.ValidationError(
                "Esta patente ya está registrada."
            )

        return value


class OrdenTrabajoSerializer(serializers.ModelSerializer):

    vehiculo_patente = serializers.CharField(
        source='vehiculo.patente',
        read_only=True
    )

    categoria_nombre = serializers.CharField(
        source='categoria.nombre',
        read_only=True
    )

    class Meta:
        model = OrdenTrabajo
        fields = '__all__'
        read_only_fields = ['fecha_creacion']

    def validate_costo_total(self, value):

        if value <= 0:
            raise serializers.ValidationError(
                "El costo total debe ser mayor a cero."
            )

        return value

    def validate(self, data):

        categoria = data.get(
            'categoria',
            getattr(self.instance, 'categoria', None)
        )

        estado = data.get(
            'estado',
            getattr(self.instance, 'estado', 'INGRESADA')
        )

        diagnostico = data.get(
            'diagnostico',
            getattr(self.instance, 'diagnostico', '')
        )

        if categoria and not categoria.activa:
            raise serializers.ValidationError({
                'categoria': 'La categoría seleccionada está inactiva.'
            })

        if estado == 'FINALIZADA' and len(diagnostico.strip()) < 15:
            raise serializers.ValidationError({
                'diagnostico': 'Debe contener al menos 15 caracteres para finalizar la orden.'
            })

        return data
