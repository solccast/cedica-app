from flask import request
from src.core.models import documentos as documents


def documents_form(num_page=1):
    # Obtengo datos de Selects.
    return {
    "tipo_documento": ["entrevista", "evaluación", "planificaciones", "evolución", "crónicas", "documental"],
    "seeker_filters": ["Titulo", "Fecha de Subida", "Tipo"],
    }


def list_documents(num_page):
    return documents.list_documents(num_page=num_page, per_page=5)


def filter_by(nombre, num_page, per_page, tipo, orden):
    documents = documents.Document()
    filtered = documents.buscar_por_tipo(tipo=tipo, valor=nombre, num_page=num_page, per_page=per_page, orden=orden)
    return filtered


def filtros_validos(match_string, category, order):
    return category != "Seleccionar tipo" and match_string and (order =='asc' or order == 'desc')


def validate_extension():
    return {'pdf', 'doc', 'xls', 'jpeg'}

def get_data_by_document():
    return {    #Columna de la derecha referencia al name de cada atr. del form
    "titulo": request.form.get("titulo"),
    "tipo": request.form.get("tipo"),
    "enlace": request.form.get("es_enlace")
    }