from flask import Flask
from src.web.helpers import handler


def create_app(env="development", static_folder=""):
    app = Flask(__name__)


    @app.route("/")
    def home():
        return "!Hola Mundo¡"
    
    
    # Error handler
    app.register_error_handler(404, handler.not_found_error)
    
    return app
