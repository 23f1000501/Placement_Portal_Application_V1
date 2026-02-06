from flask import Flask , render_template, redirect, url_for, request
from models.model import *

from blueprints.login import login_bp
from blueprints.register import register_bp


app = Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///placement.db"

db.init_app(app)

app.register_blueprint(login_bp)
app.register_blueprint(register_bp)
app.secret_key = "nitil_poddar"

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

        print("Admin and other necessary models created programmatically")




@app.route('/')
def index():
    
    return render_template("index.html")


