from flask import request, session, redirect, abort
from functools import wraps

def check_session(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if session.get('user') is None:
            return redirect('/')
        return f(*args, **kwargs)
    return decorated_function

permissions = {
    "admin": [
        "circuitos.list_circuitos",
        "circuitos.new_circuito",
        "circuitos.create_circuito",
        "circuitos.show_circuito",
        "circuitos.edit_circuito",
        "circuitos.update_circuito",
        "circuitos.delete_circuito",
        "usuarios.list_usuarios",
        "usuarios.new_usuario",
        "usuarios.create_usuario",
        "usuarios.show_usuario",
        "usuarios.edit_usuario",
        "usuarios.update_usuario",
        "usuarios.delete_usuario",
        "escuderias.list_escuderias",
        "escuderias.new_escuderia",
        "escuderias.create_escuderia",
        "escuderias.show_escuderia",
        "escuderias.edit_escuderia",
        "escuderias.update_escuderia",
        "escuderias.delete_escuderia"
    ],
    "user": [
        "circuitos.list_circuitos",
        "circuitos.new_circuito",
        "circuitos.create_circuito",
        "circuitos.show_circuito",
        "circuitos.edit_circuito",
        "circuitos.update_circuito",
        "circuitos.delete_circuito",
        "escuderias.list_escuderias",
        "escuderias.new_escuderia",
        "escuderias.create_escuderia",
        "escuderias.show_escuderia",
        "escuderias.edit_escuderia",
        "escuderias.update_escuderia",
        "escuderias.delete_escuderia"
    ]
}
def check_role(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        endpoint = request.endpoint
        role = session["user"]["role"]
        if endpoint not in permissions[role]:
            abort(403)
        return f(*args, **kwargs)
    return decorated_function