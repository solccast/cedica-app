from flask import Blueprint, request, render_template, flash, redirect, url_for, session
from src.core.consulta.models.consulta import EstadoConsulta
from src.core.consulta.services import consulta_service
from src.core.consulta import validations
from src.core.users.decorators.decorators import tiene_permiso
from src.core.users.services.services import obtener_permisos_usuario, obtener_usuario_email

bp_consultas = Blueprint('gestion_consultas', __name__, url_prefix='/gestion-consultas') 

@bp_consultas.route('/', methods=['GET'])
@tiene_permiso('consulta_index')
def index():
    """
    Ruta para obtener consultas.
    """
    query = request.args.to_dict()
    consultas = consulta_service.obtener_consultas(estado=request.args.get('status'), orden=request.args.get('orden'))
    estados = EstadoConsulta

    email = session.get('user')
    usuario_actual = obtener_usuario_email(email)
    system_admin = usuario_actual.rol.nombre == "System Admin"

    """Obtención de permisos del usuario actual."""
    permisos = obtener_permisos_usuario(email)

    return render_template('consultas/gestionar_consultas.html', consultas=consultas, estados=estados, query=query, permisos=permisos, system_admin=system_admin)
 

@bp_consultas.route('/ver/<int:id>', methods=['GET'])
@tiene_permiso('consulta_show')
def show(id):
    """
    Ruta para obtener una consulta específica.
    """
    consulta = consulta_service.obtener_consulta_por_id(id)
    if consulta:
        estados = EstadoConsulta

        email = session.get('user')
        usuario_actual = obtener_usuario_email(email)
        system_admin = usuario_actual.rol.nombre == "System Admin"

        """Obtención de permisos del usuario actual."""
        permisos = obtener_permisos_usuario(email)

        return render_template('consultas/ver_consulta.html', consulta=consulta, estados=estados, permisos=permisos, system_admin=system_admin)
    else:
        flash('Consulta no encontrada', 'danger')
        return redirect(url_for('gestion_consultas.index'))


@bp_consultas.post('/update/<int:id>')
@tiene_permiso('consulta_update')
def update(id):
    """
    Ruta para actualizar una consulta.
    """
    consulta = consulta_service.obtener_consulta_por_id(id)
    if not consulta:
        flash('Consulta no encontrada', 'danger')
        return redirect(url_for('gestion_consultas.index'))
  
    data = request.form.to_dict()
 
    try :
        validations.validar_actualizar_consulta(data)
        consulta_service.actualizar_consulta(consulta, data)
        flash('Consulta actualizada correctamente', 'success')
    except Exception as e:
        flash(f'Error al actualizar la consulta: {e}', 'danger')

    return redirect(url_for('gestion_consultas.index'))


@bp_consultas.route('/destroy/<int:id>', methods=['POST'])
@tiene_permiso('consulta_destroy')
def destroy(id):
    """
    Ruta para eliminar una consulta
    """
    consulta = consulta_service.obtener_consulta_por_id(id)
    if consulta:
        try:
            consulta_service.eliminar_consulta(consulta)
            flash('Consulta eliminada correctamente', 'success')
        except Exception as e:
            flash('Error al eliminar la consulta', 'danger')
    else:    
        flash('Consulta no encontrada', 'danger')
        
    return redirect(url_for('gestion_consultas.index'))


