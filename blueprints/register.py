from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask import current_app
from models.model import *
from werkzeug.utils import secure_filename

from datetime import datetime

import os

register_bp = Blueprint('register', __name__, url_prefix='/register')

@register_bp.route('/', methods=['GET', 'POST'])
def register_user():

    if request.method == 'GET':
        return render_template('register.html')

    if request.method == 'POST':

        user_type = request.form.get('user_type')

        if user_type == "student":

            name = request.form.get("name")
            branch = request.form.get("branch")
            year = request.form.get("year")
            roll = request.form.get("roll_number")
            contact = request.form.get("contact")
            password = request.form.get("password")

            resume_file = request.files.get("resume")
            filename = None

            if resume_file and resume_file.filename != "":
                filename = secure_filename(resume_file.filename)
                filename = f'{str(datetime.now().timestamp()).split('.')[0]}_{roll}_{filename}'
                save_path = os.path.join(current_app.config["UPLOAD_FOLDER"], filename)
                resume_file.save(save_path)
            else:
                filename = None

            
            does_student_exist = Student.query.filter_by(roll=roll).first()

            if not does_student_exist:
                student = Student(name=name, branch=branch, year=year, roll=roll, contact=contact, password=password, resume=filename)

                db.session.add(student)
                db.session.commit()

                return redirect(url_for("index"))
            else:
                flash('Student already exists', 'info')
                return redirect(url_for("index"))


        elif user_type == "company":

            username = request.form.get("username")
            company_name = request.form.get("name")
            website = request.form.get("website")
            description = request.form.get("description")
            hr_name = request.form.get("hr_name")
            hr_mobile = request.form.get("hr_contact")
            password = request.form.get("password")
            
            existing_company = Company.query.filter_by(company_name=company_name).first()

            if not existing_company:
                
                company = Company(username=username, company_name=company_name, website=website, description=description, hr_name=hr_name, hr_mobile=hr_mobile, password=password)

                db.session.add(company)
                db.session.commit()

                return redirect(url_for("index"))
            else:
                flash("Company username already exists", "info")
                return redirect(url_for("index"))
        
        else:

            return redirect(url_for("index")) # remainder for me , maybe add a flash message saying that only student or company allowed to register


