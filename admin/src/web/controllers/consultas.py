from flask import Blueprint, request, render_template, flash, redirect, url_for
from src.core.consulta.models.consulta import EstadoConsulta
from src.core.consulta.services import consulta_service
from src.core.consulta import validations
from src.core.users.decorators.decorators import tiene_permiso

bp_consultas = Blueprint('gestion_consultas', __name__, url_prefix='/gestion-consultas') 

@bp_consultas.route('/', methods=['GET'])
@tiene_permiso('consulta_index')
def index():
    """
    Ruta para obtener consultas.
    """
    queryparams = request.args.to_dict()

    pagina_actual = request.args.get('page', 1, type=int)
    queryparams.pop('page', None)

    if 'status' in queryparams: 
        try:
            validations.validar_estado(queryparams.get('status'))
        except Exception as e:
            flash(f'Error al filtrar por estado: {e}', 'danger')
            return render_template('consultas/gestionar_consultas.html', consultas=None, estados=EstadoConsulta, query=queryparams, controlador='gestion_consultas.index') 

    consultas = consulta_service.obtener_consultas(estado=queryparams.get('status'), orden=queryparams.get('orden'), page_num=pagina_actual)
    estados = EstadoConsulta

    return render_template('consultas/gestionar_consultas.html', consultas=consultas, estados=estados, query=queryparams, controlador='gestion_consultas.index')
 

@bp_consultas.route('/ver/<int:id>', methods=['GET'])
@tiene_permiso('consulta_show')
def show(id):
    """
    Ruta para obtener una consulta específica.
    """
    consulta = consulta_service.obtener_consulta_por_id(id)
    if consulta:
        estados = EstadoConsulta
        return render_template('consultas/ver_consulta.html', consulta=consulta, estados=estados)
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
        new_status = EstadoConsulta[data['status']]
        if consulta.status != new_status:
            validations.validar_cambio_de_estado(current_status=consulta.status, new_status=new_status)
        data['status'] = new_status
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
