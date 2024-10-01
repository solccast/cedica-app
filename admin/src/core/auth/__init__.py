from src.core.database import db
from src.core.auth.user import User
from src.core.bcrypt import bcrypt

def list_users():
    users = User.query.all()
    
    return users 



def create_user(**kwargs):
    '''
        Crea un usuario. Si incluye el parámetro password, lo hashea.
    '''
    hash = bcrypt.generate_password_hash(kwargs["password"].encode("utf-8"))
    kwargs["password"] = hash.decode("utf-8")

    user = User(**kwargs)
    db.session.add(user)
    db.session.commit()
    return user


def find_user_by_email(email):
    user = User.query.filter_by(email=email).first()

    return user


def assign_miembro_to_user(user_id, miembro_id):
    '''
        Asigna un miembro a un usuario.
    '''
    user = User.query.get(user_id)
    user.miembro_id = miembro_id
    db.session.commit()

    return user


def check_user(email, password):
    '''
        Verifica si el usuario existe y si la contraseña es correcta.
    '''
    user = find_user_by_email(email)
    
    if user and bcrypt.check_password_hash(user.password, password):
        print(user)
        return user

    return None