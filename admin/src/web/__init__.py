from flask import Flask, Blueprint, render_template, request
from src.web.config import config
from src.web.helpers import handler
from src.core import database
from src.web.crear_tablas import cargar_datos_iniciales
from src.web.users.routes import usuarios

def create_app(env="development", static_folder="../../static"):
    app = Flask(__name__, static_folder=static_folder)
    app.config.from_object(config[env])
    database.init_app(app)

    app.register_blueprint(usuarios)

    @app.cli.command(name="reset-db")
    def reset_db():
        database.reset()

    @app.cli.command(name="crear-tablas")
    def crear_tablas():
        cargar_datos_iniciales()

    @app.route("/")
    def home():
        return render_template("home.html")

    # Error handler
    app.register_error_handler(404, handler.not_found_error)
    
    return app