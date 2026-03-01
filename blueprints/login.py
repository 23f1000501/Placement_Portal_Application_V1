from flask import Blueprint, render_template, request, url_for, redirect, flash, session
from models.model import *

login_bp = Blueprint(
        "login",
        __name__,
        url_prefix="/login"
        )


@login_bp.route('/', methods=["POST"])
def login():
    username = request.form.get('username')
    password = request.form.get('password')
    user_type = request.form.get('user_type')
    
    if user_type.lower() == "student":

        student = Student.query.filter_by(roll=username).first()

        if student and student.password == password:
            
            if not student.is_active:
                flash("Account Deactivated, contact admin", "info")
                return redirect(url_for("index"))


            session["type"] = "student"
            session["id"] = student.id
            return redirect(url_for("student.dashboard"))
        elif student and student.password != password:
            flash("Invalid Password", "info")
            return redirect(url_for("index"))
        else:
            flash("Student doesnot exists. Kindly register", "info")
            return redirect(url_for("index"))


    elif user_type.lower() == "admin":

        admin = Admin.query.filter_by(username=username).first()

        if admin and admin.password == password:
            session["type"] = "admin"
            session["id"] = admin.id
            return redirect(url_for("admin.dashboard"))
        else:
            flash("Login Failed", "info")
            return redirect(url_for("index"))


    elif user_type.lower() == "company":

        company = Company.query.filter_by(username=username).first()

        if company and company.password == password:

            session["type"] = "company"
            session["id"] = company.id
            
            if not company.is_active:
                flash("Company Account has been Deactivated", "info")
                return redirect(url_for("index"))

            elif not company.approval_status:
                flash("Pending Admin approval", "info")
                return redirect(url_for("index"))
            else:
                return redirect(url_for("company.dashboard"))

        else:
            flash("Company doesnot exists", "info")
            return redirect(url_for("index"))

    else:
        flash("Invalid Category", "info")
        return redirect(url_for("index"))


@login_bp.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('index'))

