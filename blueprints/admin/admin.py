from flask import Blueprint, redirect, render_template, url_for, request, flash, session
from models.model import *
from sqlalchemy import or_

admin_bp = Blueprint('admin', __name__, url_prefix="/admin")

@admin_bp.route('/', methods=['GET'])
def dashboard():

    if not session.get('id') or session.get("type") != "admin":
        return redirect(url_for("index"))

    total_students = Student.query.count()
    total_companies = Company.query.count()
    total_drives = Placement_Drive.query.count()
    total_applications = Application.query.count()

    return render_template('dashboard/admin.html', total_students=total_students, total_companies=total_companies, total_drives=total_drives, total_applications=total_applications)


@admin_bp.route('/companies')
def view_companies():

    if not session.get('id') or session.get("type") != "admin":
        return redirect(url_for("index"))

    companies = Company.query.all()

    return render_template('dashboard/admin_companies.html', companies=companies)


@admin_bp.route('/approve_company/<int:id>')
def approve_company(id):

    if not session.get('id') or session.get("type") != "admin":
        return redirect(url_for("index"))

    company = Company.query.filter_by(id=id).first()

    if company:
        company.approval_status = True
        db.session.commit()
        flash(f'{company.company_name}: Approved')

    return redirect(url_for('admin.view_companies'))

@admin_bp.route('/deactivate_company/<int:id>')
def deactivate_company(id):

    if not session.get('id') or session.get("type") != "admin":
        return redirect(url_for("index"))

    company = Company.query.filter_by(id=id).first()

    if company:
        company.is_active = False
        db.session.commit()
        flash(f'{company.company_name} status: (Deactivated)')

    return redirect(url_for('admin.view_companies'))

@admin_bp.route("/search_company", methods=['POST'])
def search_company():

    if not session.get('id') or session.get('type') != 'admin':
        return redirect(url_for("index"))

    if request.method == 'GET':
        return redirect(url_for('admin.view_companies'))

    elif request.method == 'POST':
        name = request.form.get('name', '').strip()
        contact = request.form.get('contact', '').strip()
        
        companies = Company.query.filter(
                or_(
                    Company.company_name == name,
                    Company.hr_mobile == contact,
                    )
                ).all()
        return render_template('dashboard/admin_companies.html', companies=companies)
    else:
        return redirect(url_for('admin.view_companies'))







@admin_bp.route('/students')
def view_students():
    
    if not session.get('id') or session.get('type') != 'admin':
        return redirect(url_for("index"))

    students = Student.query.all()

    return render_template('dashboard/admin_students.html', students=students)

@admin_bp.route('/deactivate_student/<int:id>')
def deactivate_student(id):

    if not session.get('id') or session.get('type') != 'admin':

        return redirect(url_for("index"))

    student = Student.query.filter_by(id=id).first()

    if student:
        if student.is_active:
            student.is_active = False
        else:
            student.is_active = True
        db.session.commit()
        flash('Success!', 'info')
    
    return redirect(url_for('admin.view_students'))

@admin_bp.route('/search_student', methods=['GET', 'POST'])
def search_student():
    
    if not session.get('id') or session.get('type') != 'admin':

        return redirect(url_for("index"))

    if request.method == 'GET':
        return redirect(url_for('admin.view_students'))
    
    elif request.method == 'POST':
        
        id = request.form.get('id', -1)
        name = request.form.get('name', '').strip()
        contact = request.form.get('contact', '').strip()
        roll = request.form.get('roll', '').strip()
        
        students = Student.query.filter(
                or_(
                    Student.name == name,
                    Student.id == id,
                    Student.contact == contact,
                    Student.roll == roll
                    )
                ).all()
        return render_template('dashboard/admin_students.html', students=students)
    else:
        return redirect(url_for('admin.view_students'))




@admin_bp.route('/drives')
def view_drives():

    if not session.get('id') or session.get('type') != 'admin':
        return redirect(url_for("index"))

    drives = Placement_Drive.query.all()

    return render_template("dashboard/admin_drives.html", drives=drives)

@admin_bp.route('/approve_drive/')
def approve_drive():

    if not session.get('id') or session.get('type') != 'admin':
        return redirect(url_for("index"))

    drive = Placement_Drive.query.filter_by(id=request.args.get('id')).first()

    if drive:
        drive.status = "approved"
        db.session.commit()
        flash("Placement drive activated successfully", "info")
    
    return redirect(url_for("admin.view_drives"))

@admin_bp.route('/close_drive/<int:id>')
def close_drive(id):

    if not session.get('id') or session.get('type') != 'admin':
        return redirect(url_for("index"))

    drive = Placement_Drive.query.filter_by(id=id).first()

    if drive:
        drive.status = "closed"
        db.session.commit()
        flash("Placement drive closed successfully", "info")

    return redirect(url_for("admin.view_drives"))



@admin_bp.route('/applications')
def view_applications():

    if not session.get('id') or session.get('type') != 'admin':
        return redirect(url_for('index'))

    applications = Application.query.all()

    return render_template('dashboard/admin_applications.html', applications=applications)

@admin_bp.route('/close_application/<int:id>')
def close_application(id):

    if not session.get('id') or session.get('type') != 'admin':
        return redirect(url_for('index'))

    application= Application.query.filter_by(id=id).first()

    if application:
        if application.status == 'active':
            application.status = 'closed'
        else:
            application.status = 'active'

    flash('Success!', 'info')
    return redirect(url_for('admin.view_applications'))



