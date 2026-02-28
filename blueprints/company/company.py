from flask import Blueprint, render_template, flash, url_for, redirect, request, session, flash
from models.model import *

company_bp = Blueprint("company", __name__, url_prefix="/company")

@company_bp.route("/", methods=["GET"])
def dashboard():
    
    if session.get('id'):
        if session.get('type') == "company":

            company = Company.query.filter_by(id=session.get('id')).first()
            placement_drives = Placement_Drive.query.all()

            return render_template("dashboard/company.html", placement_drives=placement_drives, company=company)
        else:
            if session.get('type') == "admin":
                return redirect(url_for("admin.adshboard"))
            elif session.get('type') == "student":
                return redirect(url_for("student.dashboard"))
            else:
                session.clear()
                return redirect(url_for("index"))
    else:
        return redirect(url_for("index"))



@company_bp.route("/add", methods=["GET", "POST"])
def create_placement_drive():
    
    if session.get('id'):
        
        if session.get('type') == "company":
            
            if request.method == "GET":
                return render_template("dashboard/create_new_placement_drive.html")

            else:
                
                company_id = session.get("id")
                job_title = request.form.get("job_title")
                job_description = request.form.get("job_description")
                eligibility = request.form.get("eligibility")
                deadline = request.form.get("deadline")
                status = "Active"

                new_placement_drive = Placement_Drive(company_id=company_id, job_title=job_title, job_description=job_description, eligibility=eligibility, deadline=deadline, status=status)

                db.session.add(new_placement_drive)
                db.session.commit()

                return redirect(url_for("company.dashboard"))

        else:
            return redirect(url_for("company.dashboard"))

    else:
        return redirect(url_for("index"))


@company_bp.route("/delete/<int:id>", methods=["GET"])
def delete_placement_drive(id):

    if session.get('id'):

        if session.get('type') == "company":

            if request.method == "GET":

                placement_drive = Placement_Drive.query.filter_by(id=id).first()

                db.session.delete(placement_drive)
                db.session.commit()

                return redirect(url_for("company.dashboard"))

            else:
                return redirect(url_for("company.dashboard"))


        else:
            return redirect(url_for("company.dashboard"))

    else:
        return redirect(url_for("index"))


@company_bp.route("/placement_drive_detail/<int:id>", methods=['GET'])
def placement_drive_detail(id):
    if session.get('id'):

        if session.get('type') == "company":

            if request.method == "GET":

                placement_drive = Placement_Drive.query.filter_by(id=id).first()

                applications = Application.query.filter_by(drive_id=id).all()

                students_shortlisted = (db.session.query(Student, Application, Status).join(Application, Application.student_id == Student.id)).filter( Application.drive_id == id, Application.status == 'shortlisted').all()

                students_applied = (db.session.query(Student, Application, Status)).join(Application, Application.student_id == Student.id).filter( Application.drive_id == id, Application.status == 'applied').all()

                students_rejected = (db.session.query(Student, Application, Status)).join(Application, Application.student_id == Student.id).filter( Application.drive_id == id, Application.status == 'rejected').all()

                return render_template('dashboard/placement_info.html', students_applied=students_applied, students_shortlisted=students_shortlisted, students_rejected=students_rejected, placement_drive_id=id)

            else:
                return redirect(url_for("company.dashboard"))


        else:
            return redirect(url_for("company.dashboard"))

    else:
        return redirect(url_for("index"))
