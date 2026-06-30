E-commerce Django 

Descripción
Este proyecto corresponde a un e-commerce desarrollado con Django, donde se implementa un flujo completo de compra:
Catálogo → Carrito → Confirmación de pedido, con autenticación de usuarios y panel de administración para gestión de productos.

Funcionalidades principales
Autenticación
Inicio de sesión y cierre de sesión.
Dos tipos de usuarios:
Cliente: puede ver productos y usar carrito.
Administrador: gestiona productos desde el panel.

Catálogo de productos
Productos almacenados en base de datos (Django ORM).
Visualización en lista.
Detalle de producto 
CRUD completo (crear, editar, eliminar) para administradores.

Carrito de compras
Agregar productos al carrito.
Eliminar productos.
Actualizar cantidades.
Cálculo automático de:
Subtotal por producto
Total general
Confirmación de pedido

Creación de orden (Order).
Registro de productos comprados (OrderItems).
Asociación del pedido al usuario autenticado.
Navegación
Catálogo
Carrito
Login / Logout

Panel de administración (solo admin)
Validaciones
Campos obligatorios en formularios.
Cantidad > 0.
Precio > 0.
Mensajes de éxito y error para el usuario.

Tecnologías utilizadas
Python 3.x
Django
SQLite (o PostgreSQL si lo usaste)
Bootstrap (para diseño básico)
HTML / CSS

Instalación y ejecución en local
1. Clonar el proyecto
git clone https://github.com/tuusuario/tu-repo.git
cd tu-repo
2. Crear entorno virtual
python -m venv env
Activar:
Windows:
env\Scripts\activate
Mac/Linux:
source env/bin/activate
3. Instalar dependencias
pip install -r requirements.txt
4. Migraciones
python manage.py makemigrations
python manage.py migrate
5. Crear superusuario (admin)
python manage.py createsuperuser
6. Ejecutar servidor
python manage.py runserver

Rutas principales
Públicas (cliente)
/ → Catálogo de productos
/login/ → Inicio de sesión
/logout/ → Cerrar sesión
/carrito/ → Ver carrito
/checkout/ → Confirmar compra
Administración
/admin/ → Panel Django admin
/productos/ → Gestión de productos (CRUD)

Credenciales de prueba
Admin
Usuario: admin
Contraseña: fefa5949
Cliente
Usuario: cliente1
Contraseña: cliente123

Conclusión
Este proyecto implementa un flujo completo de e-commerce funcional en Django, integrando autenticación, persistencia de datos, lógica de carrito y gestión de pedidos, listo para ser presentado como portafolio.