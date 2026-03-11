from flask import Flask , session, render_template, redirect, url_for, request
from models.model import *

from blueprints.login import login_bp
from blueprints.register import register_bp
from blueprints.company.company import company_bp
from blueprints.admin.admin import admin_bp
from blueprints.student.student import student_bp

import os




app = Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///placement.db"
app.config["UPLOAD_FOLDER"] = "static/resumes"

os.makedirs(app.config["UPLOAD_FOLDER"], exist_ok=True)

db.init_app(app)

app.register_blueprint(login_bp)
app.register_blueprint(register_bp)
app.register_blueprint(company_bp)
app.register_blueprint(admin_bp)
app.register_blueprint(student_bp)
app.secret_key = "nitil_poddar"

with app.app_context():
    
    db.create_all()
    
    check_admin = Admin.query.all()
    if not check_admin:

        admin = Admin(username="admin", password="1234")
        db.session.add(admin)
        db.session.commit()

        print("Admin created programatically!!")




@app.route('/')
def index():
    
    return render_template("index.html")


