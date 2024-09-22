from flask import Flask
from src.web.config import config
from src.web.helpers import handler
from flask import render_template
from src.core import database
from src.core.users.models.usuario import Usuario
from src.web.create_tables import crear_datos_iniciales
from src.core.users.routes.crud import usuarios

def create_app(env="development", static_folder="../../static"):
    app = Flask(__name__, static_folder=static_folder)
    app.config.from_object(config[env])
    database.init_app(app)

    app.register_blueprint(usuarios)

    @app.cli.command(name="reset-db")
    def reset_db():
        database.reset()
    
    @app.cli.command(name="start-db")
    def start_db():
        crear_datos_iniciales()

    @app.route("/")
    def home():
        return render_template("home.html")

    # Error handler
    app.register_error_handler(404, handler.not_found_error)
    
    return app