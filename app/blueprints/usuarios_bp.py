from flask import Blueprint, request, redirect, render_template, session, flash, abort
from functools import wraps
from database import db
from models import User
from access_control import check_session, check_role  

usuarios_bp = Blueprint('usuarios', __name__)

@usuarios_bp.before_request
@check_session
@check_role
def before_request_usuarios_bp():
    pass


def load_usuario(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        usuario_id = request.view_args.get("usuario_id")
        if usuario_id is not None:
            usuario_requested = User.query.get(usuario_id) 
            if usuario_requested is None:
                abort(404)
            kwargs["usuario"] = usuario_requested
        return f(*args, **kwargs)
    return decorated_function

@usuarios_bp.get("/")
def list_usuarios():
    usuarios = User.query.all()
    return render_template('usuarios/list.html', usuarios=usuarios)

@usuarios_bp.get("/new")
def new_usuario():
    return render_template('usuarios/new.html')

@usuarios_bp.post("/")
def create_usuario():
    nuevo_usuario = User(
        nombre=request.form.get('username'),
        email=request.form.get('email')
    )
    nuevo_usuario.set_password(request.form.get('password'))
    
    db.session.add(nuevo_usuario)
    db.session.commit()
    
    flash("Usuario creado correctamente", "success")
    return redirect('/usuarios/')

@usuarios_bp.get("/<string:usuario_id>")
@load_usuario
def show_usuario(usuario_id, usuario):
    return render_template('usuarios/show.html', usuario=usuario)

@usuarios_bp.get("/<string:usuario_id>/edit")
@load_usuario
def edit_usuario(usuario_id, usuario):
    return render_template('usuarios/edit.html', usuario=usuario)

@usuarios_bp.post("/<string:usuario_id>/edit")
@load_usuario
def update_usuario(usuario_id, usuario):
    usuario.nombre = request.form.get('username')
    usuario.email = request.form.get('email')
    
    nueva_password = request.form.get('password')
    if nueva_password:
        usuario.set_password(nueva_password)
        
    db.session.commit()
    return redirect('/usuarios/')

@usuarios_bp.post("/<string:usuario_id>/delete")
@load_usuario
def delete_usuario(usuario_id, usuario):
    db.session.delete(usuario)
    db.session.commit()
    return redirect('/usuarios/')