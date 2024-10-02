from flask import Flask, request
from src.web.config import config
from src.web.helpers import handler, amazonas_handler
from flask import render_template
from src.core import database
from src.core import seed
from src.web.controllers.amazonas_controller import bp_amazona

def create_app(env="development", static_folder="../../static"):
    app = Flask(__name__, static_folder=static_folder)
    app.config.from_object(config[env])
    database.init_app(app)
    app.register_blueprint(bp_amazona)

    @app.cli.command(name="reset-db")
    def reset_db():
        database.reset()

    @app.cli.command(name="generate-data")
    def create_data():
        seed.run()
        

    @app.route("/")
    def home():
        return render_template("home.html", show_navbar=True)


    @app.route("/modulo_amazonas")
    def amazonas_y_jinetes():
        return render_template("amazon_and_riders.html", show_navbar=True)
    
    
    def buscar_amazonas():
        query = amazonas.query  # Base query

        # Obtener filtros del formulario de búsqueda
        nombre = request.args.get('nombre', '')
        apellido = request.args.get('apellido', '')
        dni = request.args.get('dni', '')
        profesionales = request.args.get('profesionales', '')

        # Aplicar filtros si se enviaron
        if nombre:
            query = query.filter(amazonas.nombre.ilike(f"%{nombre}%"))
        if apellido:
            query = query.filter(amazonas.apellido.ilike(f"%{apellido}%"))
        if dni:
            query = query.filter(amazonas.dni.ilike(f"%{dni}%"))
        if profesionales:
            query = query.filter(amazonas.profesionales_atienden.ilike(f"%{profesionales}%"))

        # Ejecutar la consulta y obtener los resultados
        amazonas = query.all()

        # Renderizar los resultados en la vista
        return render_template("resultados_amazonas.html", amazonas=amazonas)
    
    # Error handler
    
    app.register_error_handler(404, handler.not_found_error)
    
    return app