from src.core.board import Article

def validar_title(title):
    """
    Valida el titulo del articulo no sea vacio y tenga menos de 100 caracteres
    """
    if not title:
        raise ValueError('El título no puede estar vacío')
    if len(title) > 100:
        raise ValueError('El título no puede tener más de 100 caracteres')


def validar_summary(summary):
    """
    Valida el resumen del articulo no sea vacio y tenga menos de 300 caracteres
    """
    if not summary:
        raise ValueError('El resumen no puede estar vacío')
    if len(summary) > 300:
        raise ValueError('El resumen no puede tener más de 300 caracteres')


def validar_content(content):
    """
    Valida el contenido del articulo no sea vacio y tenga menos de 500 caracteres
    """
    if not content:
        raise ValueError('El contenido no puede estar vacío')
    if len(content) > 500:
        raise ValueError('El contenido no puede tener más de 500 caracteres')
    

def validar_status(status):
    """
    Valida el estado del articulo
    """
    if not status:
        raise ValueError('El estado no puede estar vacío')
    if status not in Article.estados():
        raise ValueError('El estado ingresado no es válido')


def validar_pagina(page):
    """Valida que el número de página sea numérico."""
    try:
        return int(page)
    except ValueError:
        raise ValueError("El valor de la página no es válido.")


def validar_actualizar_article(data):
    """
    Valida los datos para actualizar un articulo
    """
    validar_title(data['title'])
    validar_summary(data['summary'])
    validar_content(data['content'])
    validar_status(data['status'])
    


def validar_crear_article(data):
    """
    Valida los datos para crear un articulo
    """
    validar_title(data['title'])
    validar_summary(data['summary'])
    validar_content(data['content'])
    validar_status(data['status'])