from src.core.models.amazonas.amazonas import Amazona
from src.core.database import db


def create_amazona(**kwargs):
    country = Amazona(**kwargs)
    db.session.add(country)
    db.session.commit()
    return country


def list_amazonas(num_page, per_page):
    return Amazona.query.paginate(page=num_page, per_page=per_page)