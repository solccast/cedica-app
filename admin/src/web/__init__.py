from flask import Flask
from src.web.config import config
from src.web.helpers import handler
from flask import render_template
from flask_session import Session
from src.core import database
from src.core import seed
from src.web.controllers.auth import bp_auth
from src.core.bcrypt import bcrypt

session = Session()

def create_app(env="development", static_folder="../../static"):
    app = Flask(__name__, static_folder=static_folder)
    app.config.from_object(config[env])

    app.register_blueprint(bp_auth)

    #Init database
    database.init_app(app)

    #Init bcrypt
    bcrypt.init_app(app)

    #Init session
    session.init_app(app)

    @app.cli.command(name="reset-db")
    def reset_db():
        database.reset()



    @app.route("/")
    def home():
        return render_template("home.html")


    # Error handler
    app.register_error_handler(404, handler.not_found_error)
    
    return app