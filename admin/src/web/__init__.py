from flask import Flask, render_template, session as sesion, jsonify
from flask_session import Session
from flask_cors import CORS
from src.web.config import config
from src.web.helpers import handler
from src.core import database
from src.web.controllers.auth import bp_auth
from src.web.storage import storage
from src.web.controllers.miembros import bp_miembros
from src.web.controllers.amazonas import bp_amazonas
from src.web.controllers.documents import bp_documents
from src.web.controllers.usuarios import bp_usuarios
from src.web.controllers.equestrian import bp_caballos
from src.web.controllers.payments import bp_payments
from src.web.controllers.cobros import bp_cobros
from src.web.controllers.statistics import bp_stats
from src.web.api import bp_api
from src.core.bcrypt import bcrypt
from src.core import oauth
from src.core.crear_tablas import cargar_datos_iniciales
from src.core import seed
from src.web.helpers import documentos
from src.core.users.services.services import obtener_permisos_usuario, es_system_admin

session = Session()

def create_app(env="production", static_folder="../../static"):
    app = Flask(__name__, static_folder=static_folder)
    app.config.from_object(config[env])

    #Configuracion CORS 
    CORS(app, resources={r"/api/*": {"origins": ["http://localhost:5173"], 
                                     "methods": ["GET", "POST", "PUT", "DELETE", "OPTIONS"], 
                                     "allow_headers": ["Content-Type", "Authorization"] }})

    #Blueprints
    app.register_blueprint(bp_auth)
    app.register_blueprint(bp_miembros)
    app.register_blueprint(bp_amazonas)
    app.register_blueprint(bp_documents)
    app.register_blueprint(bp_usuarios)
    app.register_blueprint(bp_caballos)
    app.register_blueprint(bp_payments)
    app.register_blueprint(bp_cobros)
    app.register_blueprint(bp_stats)
    #API
    app.register_blueprint(bp_api)
   
    #Registrar object storage
    storage.init_app(app)
    
    #Init database
    database.init_app(app)

    #Init oauth
    oauth.init_app(app)

    #Init bcrypt
    bcrypt.init_app(app)

    #Init session
    session.init_app(app)

    #Route principal
    @app.route("/")
    def home():
        email = sesion.get("user")
        permisos = obtener_permisos_usuario(email)
        system_admin = es_system_admin(email)
        return render_template("home.html", permisos=permisos, system_admin=system_admin)
    
    @app.after_request
    def after_request(response):
        response.headers.add("Access-Control-Allow-Origin", "http://localhost:5173")
        response.headers.add("Access-Control-Allow-Methods", "GET, POST, PUT, DELETE, OPTIONS")
        response.headers.add("Access-Control-Allow-Headers", "Content-Type, Authorization")
        response.headers.add("Access-Control-Allow-Credentials", "true")
        return response 

    @app.cli.command(name="reset-db")
    def reset_db():
        database.reset()

    @app.cli.command(name="crear-tablas")
    def crear_tablas():
        cargar_datos_iniciales()

    @app.cli.command(name="seed-basic")
    def seed_basic():
        seed.run()

    #Error handler
    app.register_error_handler(404, handler.not_found_error)
    app.jinja_env.globals.update(doc_url=documentos.generar_url_firmada)

    return app