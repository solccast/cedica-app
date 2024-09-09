from flask import Flask
from src.web.config import config
from src.web.helpers import handler
from flask import render_template

def create_app(env="development", static_folder="../../static"):
    app = Flask(__name__, static_folder=static_folder)
    app.config.from_object(config[env])
    
    @app.route("/")
    def home():
        return render_template("home.html")
    
    # Error handler
    app.register_error_handler(404, handler.not_found_error)
    
    return app