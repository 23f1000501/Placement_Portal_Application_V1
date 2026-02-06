from flask import Blueprint, render_template, request, url_for, redirect, flash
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

        if student:
            return render_template("dashboard/student.html")
        else:
            flash("Student doesnot exists", "info")
            return redirect(url_for("index"))


    elif user_type.lower() == "admin":

        admin = Admin.query.filter_by(username=username).first()

        if admin:
            return render_template("dashboard/admin.html")
        else:
            flash("Admin doesnot exists", "info")
            return redirect(url_for("index"))


    elif user_type.lower() == "company":

        company = Company.query.filter_by(username=username).first()

        if company:
            return render_template("dashboard/company.html")
        else:
            flash("Company doesnot exists", "info")
            return redirect(url_for("index"))

    else:
        flash("Invalid Category", "info")
        return redirect(url_for("index"))




    return f"<h1>The username is {username} and user_type is {user_type}</h1>"

