from flask import Blueprint, render_template, request, url_for, redirect, flash, jsonify
from src.core.payments.models.pay import TipoPago
from src.core import equipo
from src.core.payments.services.services import crear_pago, obtener_pagos, obtener_pago_id, actualizar_pago, eliminar_pago_por_id
from src.core.users.decorators.decorators import tiene_permiso  # Importar el decorador de permisos
from src.core.payments.validations.validations import validar_registro_pago, validar_actualizar_pago, validar_eliminar_pago, validar_tipo_pago, validar_fecha
from src.core.cobros.validations import validations
from src.core import constants


bp_payments = Blueprint('payments', __name__, url_prefix='/payments')

# Ruta para listar todos los pagos
@bp_payments.get('/')
@tiene_permiso('pagos_index')
def list_pagos():
    """
    Ruta para obtener pagos.
    """
    page = request.args.get('page', 1, type=int)  # Obtener el número de página desde los parámetros
    try :
        validations.validar_filtro_fecha(request.args.get('fecha_inicio'), request.args.get('fecha_fin'))
        if request.args.get('fecha_inicio'):
            validar_fecha(request.args.get('fecha_inicio'))
            validar_fecha(request.args.get('fecha_fin'))

        if request.args.get('tipo_pago'):
            validar_tipo_pago(request.args.get('tipo_pago'))
    except Exception as error:
        flash(f'{error}', 'danger')
        return redirect(url_for('payments.list_pagos'))
    
    filtros = {
        'fecha_inicio': request.args.get('fecha_inicio'),
        'fecha_fin': request.args.get('fecha_fin'),
        'tipo_pago': request.args.get('tipo_pago'),
        'sort_by': 'fecha_pago',
        'order': request.args.get('order', 'asc')
    }

    pagos_paginados = obtener_pagos(filtros, page=page, per_page=constants.PER_PAGE)
    tipos_pago = TipoPago 

    return render_template('payments/list_payments.html', pagos=pagos_paginados.items, pagination=pagos_paginados, tipos_pago=tipos_pago)


# Ruta para crear un nuevo pago
@bp_payments.get('/nuevo')
@tiene_permiso('pagos_create')
def nuevo_pago():
    """
    Muestra el formulario para crear un nuevo pago.
    """
    empleados_disponibles = equipo.miembros_disponibles_pago()
    return render_template('payments/form_pay.html', tipo_pago=TipoPago, empleados_disponibles=empleados_disponibles)


@bp_payments.post('/nuevo')
@tiene_permiso('pagos_create')
def nuevo_pago_post():
    """
    Procesa el formulario y crea un nuevo pago.
    """
    pago_data = {
        "beneficiario": request.form.get("beneficiario"),
        "monto": request.form.get("monto"),
        "fecha_pago": request.form.get("fecha_pago"),
        "tipo_pago": request.form.get("tipo_pago"),
        "descripcion": request.form.get("descripcion")
    }    
    try:
        validar_registro_pago(pago_data)  # Validar los datos del pago
        pago_data['tipo_pago'] = TipoPago[request.form.get('tipo_pago')]
        if pago_data['tipo_pago'] == TipoPago.HONORARIOS:
            beneficiario = equipo.find_miembro_by_id(pago_data['beneficiario'])
            if beneficiario:
                pago_data['beneficiario'] = beneficiario
            else: 
                flash("El beneficiario no existe", "danger")
                return render_template('payments/form_pay.html', pago=pago_data)
        else:         
            pago_data['beneficiario'] = None   

        crear_pago(**pago_data)  # Crear el pago en la base de datos
        flash("Pago creado correctamente", "success")
        return redirect(url_for("payments.list_pagos"))
    
    except ValueError as e:
        # Mostrar el error de validación al usuario
        flash(f"Error de validación: {e}", "danger")
        return render_template('payments/form_pay.html', pago=pago_data)

    except Exception as e:
        # Manejar errores inesperados
        flash(f"Error al crear el pago: {e}", "danger")
        return render_template('payments/form_pay.html', pago=pago_data)

# Ruta para ver los detalles de un pago específico
@bp_payments.get('/<int:id>')
@tiene_permiso('pagos_show')
def detalle_pago(id):
    pago = obtener_pago_id(id)
    if not pago:
        flash("Pago no encontrado", "danger")
        return redirect(url_for('payments.list_pagos'))
    return render_template('payments/detalle_pay.html', pago=pago)

# Ruta para editar un pago existente
@bp_payments.get('/<int:id>/editar')
@tiene_permiso('pagos_update')
def editar_pago(id):
    pago = obtener_pago_id(id)
    if not pago:
        flash("Pago no encontrado", "danger")
        return redirect(url_for('payments.list_pagos'))
    return render_template('payments/form_pay.html', pago=pago)

@bp_payments.post('/<int:id>/editar')
@tiene_permiso('pagos_update')
def editar_pago_post(id):
    """
    Procesa el formulario de edición y actualiza el pago.
    """
    pago_data = {
        "beneficiario": request.form.get("beneficiario"),
        "monto": request.form.get("monto"),
        "fecha_pago": request.form.get("fecha_pago"),
        "tipo_pago": request.form.get("tipo_pago"),
        "descripcion": request.form.get("descripcion")
    }
    try:
        validar_actualizar_pago(id, pago_data)
        actualizar_pago(id, pago_data)
        flash("Pago actualizado correctamente", "success")
        return redirect(url_for("payments.detalle_pago", id=id))
    except ValueError as e:
        flash(f"Error de validación: {e}", "danger")
        return render_template('payments/form_pay.html', pago=pago_data)
    except Exception as e:
        flash(f"Error al actualizar el pago: {e}", "danger")
        return render_template('payments/form_pay.html', pago=pago_data)

# Ruta para eliminar un pago
@bp_payments.post('/<int:id>/eliminar')
@tiene_permiso('pagos_destroy') 
def eliminar_pago(id):
    try:
        validar_eliminar_pago(id)
        eliminar_pago_por_id(id)  
        flash("Pago eliminado correctamente", "success")
    except ValueError as e:
        flash(f"Error de validación: {e}", "danger")    
    except Exception as e:
        flash(f"Error al eliminar el pago: {e}", "danger")
    return redirect(url_for("payments.list_pagos"))