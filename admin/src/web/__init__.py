from flask import Flask, render_template
from flask_session import Session
from src.web.config import config
from src.web.helpers import handler
from src.core import database
from src.web.controllers.auth import bp_auth
from src.web.controllers.miembros import bp_miembros
from src.web.controllers.amazonas_controller import bp_amazonas
from src.core.bcrypt import bcrypt
from src.web.crear_tablas import cargar_datos_iniciales
from admin.src.web.controllers.usuarios import usuarios

session = Session()

def create_app(env="development", static_folder="../../static"):
    app = Flask(__name__, static_folder=static_folder)
    app.config.from_object(config[env])

    app.register_blueprint(bp_auth)
    app.register_blueprint(bp_miembros)
    
    app.register_blueprint(usuarios)

    #Init database
    database.init_app(app)
    app.register_blueprint(bp_amazonas)

    #Init bcrypt
    bcrypt.init_app(app)

    #Init session
    session.init_app(app)

    @app.cli.command(name="reset-db")
    def reset_db():
        database.reset()

    @app.cli.command(name="crear-tablas")
    def crear_tablas():
        cargar_datos_iniciales()

    # Route principal
    @app.route('/')
    def index():
        return render_template('home.html')  # Asegúrate de tener esta plantilla

    # Error handler
    app.register_error_handler(404, handler.not_found_error)
    
    return app