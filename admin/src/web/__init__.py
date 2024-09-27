from flask import Flask, request
from src.web.config import config
from src.web.helpers import handler
from flask import render_template
from src.core import database

def create_app(env="development", static_folder="../../static"):
    app = Flask(__name__, static_folder=static_folder)
    app.config.from_object(config[env])
    database.init_app(app)

    @app.cli.command(name="reset-db")
    def reset_db():
        database.reset()


    @app.route("/")
    def home():
        return render_template("home.html", show_navbar=True)


    @app.route("/modulo_amazonas")
    def amazonas_y_jinetes():
        return render_template("amazon_and_riders.html", show_navbar=True)


    # Ruta para el buscador
    @app.route('/seeker', methods=['GET', 'POST'])
    def buscador():
        # Obtener parámetros de búsqueda y filtros desde el formulario
        nombre = request.args.get('nombre', '')
        tipo = request.args.get('tipo', '')
        orden = request.args.get('orden', 'nombre-asc')

        # Simular un listado de datos (esto normalmente vendría de una base de datos)
        items = [
            {'nombre': 'DNI', 'tipo': 'documental'},
            {'nombre': 'Entrevista inicial', 'tipo': 'entrevista'},
            {'nombre': 'Plan 2024', 'tipo': 'planificaciones'}
        ]

        # Filtrar por nombre
        if nombre:
            items = [item for item in items if nombre.lower() in item['nombre'].lower()]

        # Filtrar por tipo
        if tipo and tipo != "Seleccionar tipo":
            items = [item for item in items if item['tipo'] == tipo]

        # Ordenar los resultados
        if orden == 'nombre-asc':
            items.sort(key=lambda x: x['nombre'])
        elif orden == 'nombre-desc':
            items.sort(key=lambda x: x['nombre'], reverse=True)

        # Renderizar la plantilla con los resultados
        return render_template('buscador.html', resultados=items)
    # Error handler
    
    app.register_error_handler(404, handler.not_found_error)
    
    return app