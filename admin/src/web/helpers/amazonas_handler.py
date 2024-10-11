from flask import render_template
from .utils.file_handler import get_json_data_by
from src.core.models import amazonas as amazons


def amazonas_module_render():
    diagnostics = []
    # Obtengo datos de Selects.
    diagnostics = get_json_data_by("posible-diagnostic.json", "afecciones") #Podría ser Enum
    provinces =  get_json_data_by("localities-and-provinces.json", None)
    amazonas = amazons.list_amazonas(num_page=1, per_page=5)
    kwargs = {
    "diagnostics": diagnostics,
    "provinces": provinces.keys(),
    "localities": [comuna for sublist in provinces.values() for comuna in sublist],
    "localities_dict": provinces,   # El diccionario completo que tiene provincias y localidades
    "amazonas":amazonas
    }
    return kwargs

def create_amazon():
    diagnostics = []
    # Obtengo datos de Selects.
    diagnostics = get_json_data_by("posible-diagnostic.json", "afecciones") #Podría ser Enum
    provinces =  get_json_data_by("localities-and-provinces.json", None)
    kwargs = {
    "diagnostics": diagnostics,
    "provinces": provinces.keys(),
    "localities": [comuna for sublist in provinces.values() for comuna in sublist],
    "localities_dict": provinces,   # El diccionario completo que tiene provincias y localidades
    }
    return kwargs


def list_amazons(num_page):
    kwargs = {
        "amazonas" : amazons.list_amazonas(num_page=num_page, per_page=5),
        "seeker_filters" : list_and_filters()
    }
    return kwargs


def filter_by(nombre, tipo, orden):
    amazona = amazons.Amazona()
    filtered = amazona.buscar_por_tipo(tipo=tipo, valor=nombre)
    return filtered


def list_and_filters():
    return { "seeker_options": ["Nombre", "Apellido", "DNI", "Profesionales que lo atienden"] }


def validar_filtros(match_string, category, order):
    return category != "Seleccionar tipo" and match_string and order == ('asc' or 'desc')