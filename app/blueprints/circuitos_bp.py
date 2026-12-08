from flask import Blueprint, render_template, request, redirect, abort, flash, session
from functools import wraps
from handle_files import save_file, delete_file
from database import db
from models import Circuito
from access_control import check_session, check_role

circuitos_bp = Blueprint('circuitos', __name__)
@circuitos_bp.before_request
@check_session
@check_role
def before_request_circuito_bp():
    pass

def load_circuito(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        circuito_id = request.view_args.get('circuito_id')
        
        user_id = session['user']['id']
        role = session['user']['role']
        
        if circuito_id is not None:
            query = Circuito.query.filter_by(id=circuito_id)
            
            if role != 'admin':
                query = query.filter_by(user_id=user_id)
                
            circuito_requested = query.first()
            
            if circuito_requested is None:
                abort(404)
                
            kwargs['circuito'] = circuito_requested
        return f(*args, **kwargs)
    return decorated_function


@circuitos_bp.get('/')
def list_circuitos():
    b_nombre = request.args.get('b_nombre')
    b_tipo = request.args.get('b_tipo')
    
    query = Circuito.query

    user_id = session['user']['id']
    role = session['user']['role']

    if role != 'admin':
        query = query.filter(Circuito.user_id == user_id)
    
    if b_nombre:
        query = query.filter(db.or_(
            Circuito.nombre.ilike(f"%{b_nombre}%"),
            Circuito.ubicacion.ilike(f"%{b_nombre}%")
        ))
    if b_tipo:
        query = query.filter(Circuito.tipo_circuito == b_tipo)
            
    circuitos_filtrados = query.all()

    return render_template('circuitos/list.html', circuitos=circuitos_filtrados)


@circuitos_bp.get('/new')
def new_circuito():
    return render_template('circuitos/new.html')

@circuitos_bp.post('/')
@save_file
def create_circuito(filename):
    nombre = request.form.get('nombre')
    longitud = float(request.form.get('longitud'))
    
    if longitud <= 0:
        flash("ERROR: La longitud del circuito no puede ser negativa ni cero.", "error")
        return redirect('/circuitos/new')
    
    if '/' in nombre or '=' in nombre or '(' in nombre:
        flash("ERROR: El nombre del circuito contiene caracteres no permitidos.", "error")
        return redirect('/circuitos/new')
    
    nuevo_circuito = Circuito(
        nombre=nombre,
        ubicacion=request.form.get('ubicacion'),
        tipo_circuito=request.form.get('tipo_circuito'),
        longitud=longitud,
        drs=int(request.form.get('drs')),
        imagen=filename,
        user_id=session['user']['id']
    )
    
    db.session.add(nuevo_circuito)
    db.session.commit()
    
    flash("Circuito creado correctamente", "success")
    return redirect('/circuitos/')

@circuitos_bp.get('/<int:circuito_id>')
@load_circuito
def show_circuito(circuito_id, circuito):
    return render_template('circuitos/show.html', circuito=circuito)

@circuitos_bp.get('/<int:circuito_id>/edit')
@load_circuito
def edit_circuito(circuito_id, circuito):
    return render_template('circuitos/edit.html', circuito=circuito)

@circuitos_bp.post('/<int:circuito_id>/edit')
@load_circuito
@delete_file   
@save_file
def update_circuito(circuito_id, circuito, filename):
    circuito.nombre = request.form.get('nombre')
    circuito.ubicacion = request.form.get('ubicacion')
    circuito.tipo_circuito = request.form.get('tipo_circuito')
    circuito.longitud = float(request.form.get('longitud'))
    circuito.drs = int(request.form.get('drs'))
    
    if filename:
        circuito.imagen = filename
        
    db.session.commit()
        
    flash("Circuito actualizado correctamente", "success")
    return redirect('/circuitos/')


@circuitos_bp.post('/<int:circuito_id>/delete')
@load_circuito
@delete_file
def delete_circuito(circuito_id, circuito):
    db.session.delete(circuito)
    
    db.session.commit()
    
    flash("Circuito borrado correctamente", "success")
    return redirect('/circuitos/')

@circuitos_bp.after_request
def agregar_total_circuitos(response):
    response.headers["X-Total-Circuitos"] = Circuito.query.count()
    return response