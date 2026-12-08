from database import db
from models import Circuito, User

def seedCircuito():
    admin = User.query.filter_by(email="admin@f1.com").first()
    
    if not admin:
        print("Error: Debes ejecutar el seeder de usuarios primero.")
        return

    circuito1 = Circuito(
        nombre="Monte Carlo", ubicacion="Mónaco", 
        tipo_circuito="Urbano", longitud=3.337, drs=1,
        user_id=admin.id
    )
    circuito2 = Circuito(
        nombre="Spa-Francorchamps", ubicacion="Bélgica", 
        tipo_circuito="Permanente", longitud=7.004, drs=2,
        user_id=admin.id
    )
    circuito3 = Circuito(
        nombre="Monza", ubicacion="Italia", 
        tipo_circuito="Permanente", longitud=5.793, drs=2,
        user_id=admin.id
    )

    db.session.add(circuito1)
    db.session.add(circuito2)
    db.session.add(circuito3)
    db.session.commit()
    print("Circuitos insertados correctamente y asignados al Admin.")