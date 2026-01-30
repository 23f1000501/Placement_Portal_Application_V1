from flask import Flask
from models.model import *


app = Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///placement.db"

db.init_app(app)

with app.app_context():
    
    db.create_all()
    
    check_admin = Admin.query.all()
    if not check_admin:

        admin = Admin(username="admin", password="1234")
        pending = Status(value="pending")
        approved = Status(value="aproved")
        closed = Status(value="closed")
    

        applied = Status(value="applied")
        shortlisted = Status(value="shortlisted")
        selected = Status(value="selected")
        rejected = Status(value="rejected")

        to_add = [admin, pending, approved, closed, applied, shortlisted, selected, rejected]

        for entity in to_add:
            db.session.add(entity)

        db.session.commit()



@app.route('/')
def test():

    admin = Admin.query.first()

    return f'{admin.username} + {admin.password}'



