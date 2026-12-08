from flask import Blueprint, render_template, request, redirect, abort
from functools import wraps

escuderias_bp = Blueprint('escuderias', __name__)

escuderias = [
    {
        "id": 1,
        "nombre": "Red Bull Racing",
        "logo": "logo_redbull_transparente.png",
        "jefe_equipo": "Laurent Mekies",
        "motor": "Red Bull - Ford Powertrains"
    },
    {
        "id": 2,
        "nombre": "Scuderia Ferrari HP",
        "logo": "ferrari_logo_transparente.png",
        "jefe_equipo": "Fred Vasseur",
        "motor": "Ferrari 066/7 Hybrid"
    },
    {
        "id": 3,
        "nombre": "Mercedes AMG-Petronas F1",
        "logo": "mercedes_logo_transparente.png",
        "jefe_equipo": "Toto Wolff",
        "motor": "Mercedes M17 E-Performance"
    }
]

def siguiente_id_escuderia():
    max_id = 0
    for e in escuderias:
        if e["id"] > max_id:
            max_id = e["id"]
    return max_id + 1

def buscar_escuderia(escuderia_id):
    for e in escuderias:
        if e["id"] == escuderia_id:
            return e
    abort(404)


def load_escuderia(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        escuderia_id = request.view_args.get("escuderia_id")
        if escuderia_id is not None:
            escuderia_requested = buscar_escuderia(escuderia_id)
            kwargs["escuderia"] = escuderia_requested
        return f(*args, **kwargs)
    return decorated_function

@escuderias_bp.get('/')
def list_escuderias():
    return render_template('escuderias/list.html', escuderias=escuderias)

@escuderias_bp.get('/new')
def new_escuderia():
    return render_template('escuderias/new.html')

@escuderias_bp.post('/')
def create_escuderia():
    nueva_escuderia = {
        "id": siguiente_id_escuderia(),
        "nombre": request.form.get('nombre'),
        "logo": "f1.png", 
        "jefe_equipo": request.form.get('jefe_equipo'),
        "motor": request.form.get('motor')
    }
    
    escuderias.append(nueva_escuderia)
    return redirect('/escuderias/')

@escuderias_bp.get('/<int:escuderia_id>/edit')
@load_escuderia
def edit_escuderia(escuderia_id, escuderia):
    return render_template('escuderias/edit.html', escuderia=escuderia)

@escuderias_bp.post('/<int:escuderia_id>/edit')
@load_escuderia
def update_escuderia(escuderia_id, escuderia):
    escuderia['nombre'] = request.form.get('nombre')
    escuderia['jefe_equipo'] = request.form.get('jefe_equipo')
    escuderia['motor'] = request.form.get('motor')
    return redirect('/escuderias/')

@escuderias_bp.post('/<int:escuderia_id>/delete')
@load_escuderia
def delete_escuderia(escuderia_id, escuderia):
    escuderias.remove(escuderia)
    return redirect('/escuderias/')