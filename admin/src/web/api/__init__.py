from flask import Blueprint, jsonify
from src.web.api.article import bp_articles
from src.web.api.contact import bp_messages

bp_api = Blueprint("api", __name__, url_prefix="/api")

bp_api.register_blueprint(bp_articles)
bp_api.register_blueprint(bp_messages)