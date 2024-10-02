import json
import csv
import os

# Función para procesar un archivo de texto
def get_text_data(file_name):
    """Obtengo contenido en texto del archivo file_name ubicado dentro de data-forms"""
    file_path = os.path.join(os.getcwd(), 'src', 'core', 'data', 'data-forms', file_name)
    try:
        with open(file_path, 'r') as file:
            # Leer todas las líneas y quitar espacios en blanco
            afecciones = [line.strip() for line in file.readlines()]
        return afecciones
    except FileNotFoundError:
        raise Exception(f"Archivo {file_path} no encontrado")

# Función para procesar un archivo JSON
def get_json_data_by(file_path, campo):
    """Obtengo contenido del campo indicado y el contenido JSON del archivo file_name ubicado en data-forms"""
    file_path = os.path.join(os.getcwd(), 'src', 'core', 'data', 'data-forms', file_path)
    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            data = json.load(file)
            if campo is None:
                return data 
        field = data.get(campo, [])
        return field
    except FileNotFoundError:
        raise Exception(f"Archivo {file_path} no encontrado")
    except json.JSONDecodeError:
        raise Exception(f"Error al decodificar el archivo JSON {file_path}")

# Función para procesar un archivo CSV
def procesar_archivo_csv(file_path, campo):
    afecciones = []
    try:
        with open(file_path, 'r') as file:
            reader = csv.DictReader(file)
            for row in reader:
                if campo in row:
                    afecciones.append(row[campo])
        return afecciones
    except FileNotFoundError:
        raise Exception(f"Archivo {file_path} no encontrado")
    except KeyError:
        raise Exception(f"Campo {campo} no encontrado en el archivo CSV")