from database import db
from models import User

def seedUser():
    admin = User(nombre="Admin", email="admin@f1.com", role="admin")
    admin.set_password("1234")
    
    user = User(nombre="Invitado", email="invitado@f1.com", role="user")
    user.set_password("1234")

    db.session.add(admin)
    db.session.add(user)
    db.session.commit()

    print("User data inserted successfully.")