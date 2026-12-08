from database import db 

class Circuito(db.Model):
    __tablename__ = 'circuito'
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    nombre = db.Column(db.String(255), nullable=False)
    ubicacion = db.Column(db.String(255), nullable=False)
    tipo_circuito = db.Column(db.String(255), nullable=False)
    longitud = db.Column(db.Float, nullable=False) 
    drs = db.Column(db.Integer, nullable=False)
    imagen = db.Column(db.String(120), nullable=True, unique = True)
    user_id = db.Column(db.String(36), db.ForeignKey('user.id'), nullable=False)
    user = db.relationship('User', backref='circuitos', lazy='select')