from rest_framework.permissions import BasePermission, SAFE_METHODS


class PermisoRol(BasePermission):

    message = 'Tu rol no tiene permiso para realizar esta operación.'

    def has_permission(self, request, view):

        usuario = request.user

        if not usuario.is_authenticated:
            return False

        if usuario.is_superuser or usuario.groups.filter(
            name='Administrador'
        ).exists():
            return True

        if usuario.groups.filter(name='Tecnico').exists():

            return request.method in SAFE_METHODS or (
                getattr(view, 'basename', '') == 'ordenes'
                and request.method in ('POST', 'PUT', 'PATCH')
            )

        if usuario.groups.filter(name='Consulta').exists():
            return request.method in SAFE_METHODS

        return False