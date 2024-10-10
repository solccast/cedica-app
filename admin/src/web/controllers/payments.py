from flask import Blueprint, render_template, request, url_for, redirect, flash, jsonify
from src.core.payments.services import crear_pago, obtener_pagos, obtener_pago_id, actualizar_pago, eliminar_pago

# Definir el Blueprint para el módulo de pagos
bp_payments = Blueprint('payments', __name__, url_prefix='/payments')

# Ruta para listar todos los pagos
@bp_payments.get('/')
def list_pagos():
    filtros = {
        'fecha_inicio': request.args.get('fecha_inicio'),
        'fecha_fin': request.args.get('fecha_fin'),
        'tipo_pago': request.args.get('tipo_pago'),
    }
    pagos = obtener_pagos(filtros)
    headers = ["ID", "Beneficiario", "Monto", "Fecha de Pago", "Tipo de Pago", "Descripción", "Acciones"]
    return render_template('payments/list_payments.html', pagos=pagos, headers=headers)

# Ruta para crear un nuevo pago
@bp_payments.get('/nuevo')
def nuevo_pago():
    """
    Muestra el formulario para crear un nuevo pago.
    """
    return render_template('payments/form_pay.html')

@bp_payments.post('/nuevo')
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
        crear_pago(pago_data)
        flash("Pago creado correctamente", "success")
        return redirect(url_for("payments.list_pagos"))
    except Exception as e:
        flash(f"Error al crear el pago: {e}", "danger")
        return render_template('payments/form_pay.html')

# Ruta para ver los detalles de un pago específico
@bp_payments.get('/<int:id>')
def detalle_pago(id):
    pago = obtener_pago_id(id)
    if not pago:
        flash("Pago no encontrado", "danger")
        return redirect(url_for('payments.list_pagos'))
    return render_template('payments/detalle_pay.html', pago=pago)

# Ruta para editar un pago existente
@bp_payments.get('/<int:id>/editar')
def editar_pago(id):
    pago = obtener_pago_id(id)
    if not pago:
        flash("Pago no encontrado", "danger")
        return redirect(url_for('payments.list_pagos'))
    return render_template('payments/form_pay.html', pago=pago)

@bp_payments.post('/<int:id>/editar')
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
        actualizar_pago(id, pago_data)
        flash("Pago actualizado correctamente", "success")
        return redirect(url_for("payments.detalle_pago", id=id))
    except Exception as e:
        flash(f"Error al actualizar el pago: {e}", "danger")
        return render_template('payments/form_pay.html', pago=pago_data)

# Ruta para eliminar un pago
@bp_payments.post('/<int:id>/eliminar')
def eliminar_pago(id):
    try:
        eliminar_pago(id)
        flash("Pago eliminado correctamente", "success")
    except Exception as e:
        flash(f"Error al eliminar el pago: {e}", "danger")
    return redirect(url_for("payments.list_pagos"))