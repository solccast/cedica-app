from src.core.database import db
from flask_sqlalchemy import SQLAlchemy
from datetime import date


class Amazona(db.Model):
    __tablename__ = 'amazonas'
    
    id = db.Column(db.Integer, primary_key=True)
    
    # Datos personales
    nombre = db.Column(db.String(100), nullable=False)
    apellido = db.Column(db.String(100), nullable=False)
    dni = db.Column(db.String(20), unique=True, nullable=False)
    edad = db.Column(db.Integer)
    fecha_nacimiento = db.Column(db.Date)
    lugar_nacimiento = db.Column(db.String(200))  # localidad y provincia
    domicilio_actual = db.Column(db.String(300))  # calle, nro, depto., localidad, provincia
    telefono_actual = db.Column(db.String(20))
    contacto_emergencia = db.Column(db.String(20))
    tel_emergencia = db.Column(db.String(20))
    profesionales_asociados = db.Column(db.String(200), nullable=True)  # Campo para los profesionales asociados


    @staticmethod
    def buscar_por_nombre(nombre, num_page=1, per_page=5, campo=None, orden=None):
        """Filtra amazonas por nombre con paginación y ordenación."""
        query = Amazona.query.filter(Amazona.nombre.ilike(f"%{nombre}%"))
        if campo and orden:
            query = Amazona.ordenar_por_campo(query, campo, orden)
        return query.paginate(page=num_page, per_page=per_page)

    @staticmethod
    def buscar_por_apellido(apellido, num_page=1, per_page=5, campo=None, orden=None):
        """Filtra amazonas por apellido con paginación y ordenación."""
        query = Amazona.query.filter(Amazona.apellido.ilike(f"%{apellido}%"))
        if campo and orden:
            query = Amazona.ordenar_por_campo(query, campo, orden)
        return query.paginate(page=num_page, per_page=per_page)

    @staticmethod
    def buscar_por_profesionales(profesionales, num_page=1, per_page=5, campo=None, orden=None):
        """Filtra amazonas por profesionales asociados con paginación y ordenación."""
        query = Amazona.query.filter(Amazona.profesionales_asociados.ilike(f"%{profesionales}%"))
        if campo and orden:
            query = Amazona.ordenar_por_campo(query, campo, orden)
        return query.paginate(page=num_page, per_page=per_page)
    
    @staticmethod
    def buscar_por_dni(profesionales, num_page=1, per_page=5, campo=None, orden=None):
        """Filtra amazonas por profesionales asociados con paginación y ordenación."""
        query = Amazona.query.filter(Amazona.profesionales_asociados.ilike(f"%{profesionales}%"))
        if campo and orden:
            query = Amazona.ordenar_por_campo(query, campo, orden)
        return query.paginate(page=num_page, per_page=per_page)

    @staticmethod
    def buscar_por_tipo(tipo, valor):
        funciones_busqueda = {
            'Nombre': Amazona.buscar_por_nombre,
            'Apellido': Amazona.buscar_por_apellido,
            'DNI': Amazona.buscar_por_dni,
            'Profesionales': Amazona.buscar_por_profesionales
        }
        # Llama a la función correspondiente y retorna el resultado
        buscar_func = funciones_busqueda.get(tipo)
        if buscar_func:
            return buscar_func(valor)
        else:
            raise ValueError(f"Tipo de búsqueda no válido. (Tipo => {tipo}, Valor => {valor})")


    @staticmethod
    def ordenar_por_campo(query, campo, orden):
        """Ordena los resultados por un campo especificado antes de paginar."""
        if orden == 'asc':
            return query.order_by(getattr(Amazona, campo).asc())
        elif orden == 'desc':
            return query.order_by(getattr(Amazona, campo).desc())
        else:
            raise ValueError("El orden debe ser 'asc' o 'desc'.")


    def __repr__(self):
        return f'<Amazona {self.nombre} {self.apellido} - DNI: {self.dni}>'
