from flask import Blueprint, request, render_template, flash, redirect, url_for
from src.core.users.services import services
from src.core.users.validations import validations

# Definición del blueprint.
usuarios = Blueprint('usuarios', __name__, url_prefix='/usuarios')

@usuarios.route('/', methods=['GET'])
def listar_usuarios():
    # Obtener los parámetros de búsqueda y ordenamiento de la consulta.
    query_params = request.args

    # Llamar al servicio para obtener los usuarios.
    usuarios_paginados = services.obtener_usuarios(query_params)

    # Pasar los datos a la plantilla y renderizarla.
    return render_template('listar_usuarios.html', usuarios=usuarios_paginados)

@usuarios.route('/crear', methods=['GET', 'POST'])
def crear_usuario():
    if request.method == 'POST':
        # Obtiene los datos del formulario
        data = {
            'email': request.form['email'],
            'alias': request.form['alias'],
            'password': request.form['password'],
            'activo': request.form['activo'] == 'true',  # Convierte la cadena a booleano
            'bloqueado': request.form['bloqueado'] == 'true',  # Convierte la cadena a booleano
            'rol_id': request.form['rol_id']  # Asegúrate de que este campo esté presente en el formulario
        }
        try:
            validations.validar_crear_usuario(data)
            services.crear_usuario(data)  # Llama a tu servicio para crear el usuario
            flash('Usuario creado exitosamente', 'success')
            return redirect(url_for('usuarios.listar_usuarios'))  # Redirige a la lista de usuarios
        except Exception as e:
            flash(f'Ocurrió un error al crear el usuario: {e}', 'error')
            return redirect(url_for('usuarios.crear_usuario'))  # Redirige de vuelta al formulario si hay un error

    return render_template('crear_usuario.html')  # Renderiza el formulario de creación de usuario