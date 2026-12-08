from flask import Flask, request, render_template, send_from_directory
import os
import logging

from sqlalchemy_utils import create_database, database_exists
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from database import db
from models import Circuito

import click
from flask.cli import with_appcontext

from flasgger import Swagger

from blueprints.circuitos_bp import circuitos_bp
from blueprints.escuderias_bp import escuderias_bp
from blueprints.usuarios_bp import usuarios_bp
from blueprints.auth_bp import auth_bp
from blueprints.api_v1_bp import api_v1_bp  

from logger import logger
import otel_config  
from opentelemetry.instrumentation.flask import FlaskInstrumentor


app = Flask(__name__, static_folder='public', static_url_path="", template_folder='templates')

app.config['SWAGGER'] = {
    'title': 'API F1 - Circuitos',
    'uiversion': 3,
    'openapi': '3.0.3'
}
swagger = Swagger(app, template_file='openapi.yaml')

app.register_blueprint(circuitos_bp, url_prefix='/circuitos')
app.register_blueprint(escuderias_bp, url_prefix='/escuderias')
app.register_blueprint(usuarios_bp, url_prefix='/usuarios')
app.register_blueprint(auth_bp, url_prefix='/auth')
app.register_blueprint(api_v1_bp, url_prefix='/api/v1/circuitos')  

app.logger.handlers.clear()
for handler in logger.handlers:
    app.logger.addHandler(handler)
app.logger.setLevel(logging.INFO)

werkzeug_logger = logging.getLogger('werkzeug')
werkzeug_logger.handlers.clear()
for handler in logger.handlers:
    werkzeug_logger.addHandler(handler)
werkzeug_logger.setLevel(logging.INFO)

FlaskInstrumentor().instrument_app(app)

app.secret_key = os.environ.get('SECRET_KEY', 'dev-secret-key')

app.config['UPLOAD_FOLDER'] = os.path.join(app.root_path, 'assets', 'images')
app.config['THUMBNAIL_FOLDER'] = os.path.join(app.root_path, 'assets', 'thumbnails')
app.config['ALLOWED_EXTENSIONS'] = {'png', 'jpg', 'jpeg'}

app.config['SQLALCHEMY_DATABASE_URI'] = os.environ.get(
    'DATABASE_URL', 'mysql+mysqlconnector://root:password@localhost/f1_data_project'
)
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db.init_app(app)
migrate = Migrate(app, db)

if not database_exists(app.config['SQLALCHEMY_DATABASE_URI']):
    create_database(app.config['SQLALCHEMY_DATABASE_URI'])

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/download/<filename>')
def download(filename):
    return send_from_directory(os.path.join(app.root_path, 'assets/images'), filename)

@app.route('/thumbnails/<filename>')
def thumbnails(filename):
    return send_from_directory(app.config['THUMBNAIL_FOLDER'], filename)

@app.errorhandler(404)
def page_not_found(e):
    return render_template('error404.html'), 404

@app.errorhandler(500)
def internal_server_error(e):
    return render_template('error500.html'), 500

@click.command(name='seed')
@with_appcontext
def seed():
    from models.seeders import seedCircuito, seedUser
    seedUser()
    seedCircuito()

app.cli.add_command(seed)

if __name__ == '__main__':
    app.run(debug=False)