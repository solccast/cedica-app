from flask import Flask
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
        return render_template("amazonas_y_jinetes.html", show_navbar=True)

    # Error handler
    
    app.register_error_handler(404, handler.not_found_error)
    
    return app