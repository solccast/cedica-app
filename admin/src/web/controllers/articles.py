from flask import Blueprint, request, redirect, url_for, flash, render_template, session
from src.core.users.decorators.decorators import tiene_permiso
from src.core.users.services.services import obtener_permisos_usuario, obtener_usuario_email
from src.core.board import validations
from src.core import board


bp_gestion_articles = Blueprint('gestion_articles', __name__, url_prefix='/gestion-articles')

@bp_gestion_articles.get('/')
@tiene_permiso('contenido_index')
def index():
    """
    Ruta para obtener el listado de articulos 
    """

    query = request.args.to_dict()
    articles = board.list_articles(author=request.args.get('author'), published_from=request.args.get('published_from'), published_to=request.args.get('published_to'), page=request.args.get('page'), per_page=request.args.get('per_page'))


    email = session.get('user')
    usuario_actual = obtener_usuario_email(email)
    system_admin = usuario_actual.rol.nombre == "System Admin"

    """Obtención de permisos del usuario actual."""
    permisos = obtener_permisos_usuario(email)

    return render_template('articulos/listar_articulos.html', articles=articles, query=query, permisos=permisos, system_admin=system_admin)


@bp_gestion_articles.get('/ver/<int:id>')
@tiene_permiso('contenido_show')
def show(id):
    """
    
    """
    try:
        article = board.find_article_by_id(id)
    except Exception as e:
        flash('Articulo no encontrado', 'danger')
        return redirect(url_for('gestion_articles.index')) 


    email = session.get('user')
    usuario_actual = obtener_usuario_email(email)
    system_admin = usuario_actual.rol.nombre == "System Admin"

    """Obtención de permisos del usuario actual."""
    permisos = obtener_permisos_usuario(email)

    return render_template('articulos/')


@bp_gestion_articles.get('/update/<int:id>')
@tiene_permiso('contenido_update')
def update_get(id):
    """
    Ruta para obtener la vista de actualizar un articulo
    """
    try:
        article = board.find_article_by_id(id)
    except Exception as e:
        flash('Articulo no encontrado', 'danger')
        return redirect(url_for('gestion_articles.index')) 

    return render_template('articulos/actualizar_articulo.html', article=article)


@bp_gestion_articles.post('/update/<int:id>')
@tiene_permiso('contenido_update')
def update(id):
    """
    Ruta para actualizar un articulo
    """

    article = board.find_article_by_id(id)
    if not article:
        flash('Articulo no encontrado', 'danger')
        return redirect(url_for('gestion_articles.index'))

    data = request.form.to_dict()
    try:
        validations.validar_actualizar_article(data)
        board.update_article(article=article, data=data)
        flash('Articulo actualizado correctamente', 'success')
    except Exception as e:
        flash(f'Error al acatualizar el artículo: {e}', 'danger')

    return redirect(url_for('gestion_articles.index'))


@bp_gestion_articles.post('/delete/<int:id>')
@tiene_permiso('contenido_destroy')
def delete(id):
    """
    Ruta para eliminar un articulo
    """
    article = board.find_article_by_id(id)
    if article:
        board.delete_article(article)
        flash('Artículo eliminado correctamente', 'success')
    else:
        flash('Artículo no encontrado', 'danger')

    return redirect(url_for('gestion_articles.index'))
        

@bp_gestion_articles.get('/create')
def create():
    """
    Ruta para crear un articulo
    """


    return render_template('articulos/crear_articulo.html')


@bp_gestion_articles.post('/create')
def create_article_post():
    """
    
    """

    data = request.form.to_dict()
    try:
        validations.validar_crear_article(data)
        author = obtener_usuario_email(session.get('user'))
        data['author'] = author.alias
        board.create_article(**data)
        flash('Artículo creado correctamente', 'success')
    except Exception as e:
        flash(f'Error al crear el artículo: {e}', 'danger')

    return redirect(url_for('gestion_articles.index'))