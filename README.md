# RutaSur API - Evaluación 4

## Descripción

API REST desarrollada para gestionar los clientes, vehículos, categorías de servicios y órdenes de trabajo de un taller automotriz.

El sistema permite realizar operaciones CRUD, validar información y controlar el acceso mediante autenticación JWT y roles de usuario.

## Tecnologías utilizadas

- Python
- Django
- Django REST Framework
- MySQL
- Simple JWT
- Postman
- Python-dotenv

## Instalación

1. Abrir la carpeta del proyecto en Visual Studio Code.
2. Instalar las dependencias:

```bash
py -m pip install -r requirements.txt
```

3. Crear la base de datos rutasur_db en MySQL.
4. Copiar el archivo .env.example como .env y configurar las credenciales de MySQL y la clave secreta de Django.
5. Si se utiliza el respaldo SQL entregado, importarlo mediante MySQL Workbench.
6. Ejecutar las migraciones:

```bash
py manage.py migrate
```

7. Si no existe un administrador, crearlo:

```bash
py manage.py createsuperuser
```

8. Iniciar el servidor:

```bash
py manage.py runserver
```

URL base: http://127.0.0.1:8000

## Autenticación

Se utiliza JWT para proteger los recursos de la API.

- POST /api/token/ : Obtener tokens.
- POST /api/token/refresh/ : Renovar el token de acceso.

Ejemplo de autenticación:

```json
{
    "username": "admin",
    "password": "1309"
}
```

Las solicitudes protegidas deben incluir el token de acceso mediante Authorization: Bearer Token.

## Roles de usuario

- Administrador: acceso completo a los recursos.
- Técnico: consulta de recursos y creación y modificación de órdenes de trabajo.
- Consulta: acceso de solo lectura.

Los usuarios técnico y consulta deben pertenecer a los grupos Tecnico y Consulta, respectivamente.

## Endpoints disponibles

| Recurso | Endpoint |
|---|---|
| Clientes | /api/clientes/ |
| Categorías | /api/categorias/ |
| Vehículos | /api/vehiculos/ |
| Órdenes de trabajo | /api/ordenes/ |

Los recursos permiten las operaciones GET, POST, PUT, PATCH y DELETE, según los permisos del usuario.

Para consultar, modificar o eliminar un registro específico, se debe agregar su ID al endpoint.

Ejemplo: /api/clientes/1/

## Ejemplos de solicitudes JSON

### Crear cliente

POST /api/clientes/

```json
{
    "rut": "44444444-4",
    "nombre": "Cliente Ejemplo",
    "correo": "ejemplo@example.com",
    "telefono": "900000004"
}
```

### Crear categoría

POST /api/categorias/

```json
{
    "nombre": "Suspensión",
    "descripcion": "Revisión del sistema de suspensión.",
    "activa": true
}
```

### Crear vehículo

POST /api/vehiculos/

```json
{
    "patente": "QRST90",
    "marca": "Toyota",
    "modelo": "Corolla",
    "anio": 2022,
    "propietario": 1
}
```

### Crear orden de trabajo

POST /api/ordenes/

```json
{
    "folio": "OT-EJEMPLO",
    "vehiculo": 1,
    "categoria": 1,
    "diagnostico": "Revisión general del vehículo.",
    "costo_total": 45000,
    "estado": "INGRESADA"
}
```

### Filtrar categorías

- GET /api/categorias/?activa=true
- GET /api/categorias/?activa=false

## Validaciones implementadas

- Formato y unicidad del RUT.
- Formato y unicidad del correo electrónico.
- Nombre único de categoría.
- Normalización y unicidad de patentes.
- Año del vehículo entre 1960 y 2027.
- Costo de la orden mayor que cero.
- Rechazo de categorías inactivas en órdenes.
- Diagnóstico mínimo de 15 caracteres al finalizar una orden.
- Protección de registros relacionados con órdenes de trabajo.
- Unicidad del folio.

## Base de datos

La base de datos contiene los siguientes registros de ejemplo:

- 3 clientes.
- 3 categorías de servicios.
- 4 vehículos.
- 6 órdenes de trabajo.

Se incluyen órdenes con estados INGRESADA, EN_REPARACION y FINALIZADA.

## Pruebas

Las pruebas se realizaron mediante Postman utilizando una colección de 75 solicitudes.

La ejecución completa del 18 de diciembre de 2026 obtuvo:

- 149 comprobaciones aprobadas.
- 0 comprobaciones fallidas.
- 0 errores.

Se verificaron operaciones CRUD, autenticación, permisos, validaciones, filtros y relaciones entre modelos.

Para repetir las pruebas, importar la colección, configurar las contraseñas locales de los usuarios y ejecutar las solicitudes en orden.

## Autor

Sebastián Alfredo Jara Verdugo

INACAP - Programación Backend - Evaluación 4.