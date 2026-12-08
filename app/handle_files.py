import os
import uuid
from functools import wraps
from flask import request, redirect, current_app, flash
from PIL import Image 

def allowed_file(filename): 
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in current_app.config['ALLOWED_EXTENSIONS']

def save_file(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        file = request.files['file'] if 'file' in request.files else None 
        kwargs['filename'] = None
        
        if file:
            if not allowed_file(file.filename): 
                flash('ERROR: Extensión no permitida. Solo .png, .jpg o .jpeg', 'error')
                return redirect(request.url)
            
            filename = f"{uuid.uuid4()}.{file.filename.rsplit('.', 1)[1].lower()}" 
            kwargs['filename'] = filename
            
            os.makedirs(current_app.config['UPLOAD_FOLDER'], exist_ok=True)
            os.makedirs(current_app.config['THUMBNAIL_FOLDER'], exist_ok=True)
            
            file_path = os.path.join(current_app.config['UPLOAD_FOLDER'], filename)
            file.save(file_path)
            
            thumbnail_path = os.path.join(current_app.config['THUMBNAIL_FOLDER'], filename)
            with Image.open(file_path) as img:
                img.thumbnail((250, 250)) 
                img.save(thumbnail_path)
            
        return f(*args, **kwargs)
    return decorated_function

def delete_file(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        circuito = kwargs.get('circuito') 
        
        if circuito:
            filename = circuito.imagen 
            
            if filename:
                file_path = os.path.join(current_app.config['UPLOAD_FOLDER'], filename)
                
                if os.path.exists(file_path): 
                    os.remove(file_path) 
                    
        return f(*args, **kwargs)
    return decorated_function