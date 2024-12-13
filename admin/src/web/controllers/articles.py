from flask import Blueprint, request, redirect, url_for, flash, render_template, session
from src.core.users.decorators.decorators import tiene_permiso
from src.core.users.services.services import obtener_usuario_id
from src.core.board import validations
from src.core import constants
from src.core import board

bp_gestion_articles = Blueprint('gestion_articles', __name__, url_prefix='/gestion-articles')

@bp_gestion_articles.get('/')
@tiene_permiso('contenido_index')
def index():
    """Ruta para obtener el listado de artículos."""

    query = request.args.to_dict()
    try:
        pagina = validations.validar_pagina(query.get('page', 1))
        per_page = validations.validar_pagina(query.get('per_page', constants.PER_PAGE))
        query.pop('page', None)
    except Exception as e:
        flash(f'Error: {e}', 'danger')
        return redirect(url_for('gestion_articles.index'))

    estado = query.get('status', None)
    if estado:
        try: 
            validations.validar_status(estado)
        except Exception as e:
            flash(f'Error: {e}', 'danger')
            return redirect(url_for('gestion_articles.index'))
        
    articles = board.list_articles(author=query.get('author'), page=pagina, status=estado, per_page=per_page, sort_by=query.get('sort_by', 'asc'))

    return render_template('articulos/listar_articulos.html', articles=articles, query=query)


@bp_gestion_articles.get('/update/<int:id>')
@tiene_permiso('contenido_update')
def update_get(id):
    """Ruta para obtener la vista de actualizar un artículo."""

    try:
        article = board.find_article_by_id(id)
    except Exception as e:
        flash('Articulo no encontrado', 'danger')
        return redirect(url_for('gestion_articles.index')) 

    estados = board.Article.estados()
    return render_template('articulos/actualizar_articulo.html', article=article, estados=estados)


@bp_gestion_articles.post('/update/<int:id>')
@tiene_permiso('contenido_update')
def update(id):
    """Ruta para actualizar un artículo."""

    article = board.find_article_by_id(id)
    if not article:
        flash('Articulo no encontrado', 'danger')
        return redirect(url_for('gestion_articles.index'))

    data = request.form.to_dict()
    try:
        validations.validar_actualizar_article(data)
        board.update_article(article=article, **data)
        flash('Articulo actualizado correctamente', 'success')
    except Exception as e:
        flash(f'Error al acatualizar el artículo: {e}', 'danger')
    return redirect(url_for('gestion_articles.index'))


@bp_gestion_articles.post('/delete/<int:id>')
@tiene_permiso('contenido_destroy')
def delete(id):
    """Ruta para eliminar un artículo."""

    article = board.find_article_by_id(id)
    if article:
        board.delete_article(article)
        flash('Artículo eliminado correctamente', 'success')
    else:
        flash('Artículo no encontrado', 'danger')
    return redirect(url_for('gestion_articles.index'))
        

@bp_gestion_articles.get('/create')
@tiene_permiso('contenido_create')
def create():
    """Ruta para renderizar el formulario de creación de un artículo."""

    return render_template('articulos/crear_articulo.html')


@bp_gestion_articles.post('/create')
@tiene_permiso('contenido_create')
def create_article_post():
    """Ruta para crear un artículo."""

    data = request.form.to_dict()
    try:
        validations.validar_crear_article(data)
        author = obtener_usuario_id(session.get('user'))
        data['author'] = author.alias
        board.create_article(**data)
        flash('Artículo creado correctamente', 'success')
    except Exception as e:
        flash(f'Error al crear el artículo: {e}', 'danger')
        return redirect(url_for('gestion_articles.create'))
    return redirect(url_for('gestion_articles.index'))