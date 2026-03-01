from flask import Blueprint, render_template, flash, url_for, redirect, request, session, flash
from models.model import *

company_bp = Blueprint("company", __name__, url_prefix="/company")


@company_bp.route('/')
def dashboard():
    print(f'{session.get("id")}:{session.get("type")}')
    if not session.get('id') or session.get('type') != 'company':
        print("redirecting to index")
        return redirect(url_for('index'))
    
    company = Company.query.filter_by(id = session.get('id')).first()
    drives = Placement_Drive.query.filter_by(company_id=company.id).all()


    return render_template('dashboard/company.html', company=company, drives=drives)


@company_bp.route('/create_drive', methods=['POST'])
def create_drive():

    if not session.get('id') or session.get('type') != 'company':
        return redirect(url_for('index'))

    job_title = request.form.get('job_title', "")
    job_description = request.form.get('job_description', "")
    eligibility = request.form.get('eligibility', "")
    deadline = request.form.get('deadline', "")

    if len(job_title) == 0 or len(job_description) == 0 or len(eligibility) == 0 or len(deadline) == 0:
        flash("Missing details in placement drive form", "info")
        return redirect(url_for('company.dashboard'))
    
    else:

        new_drive = Placement_Drive(job_title=job_title, job_description=job_description, eligibility=eligibility, deadline=deadline, status='pending', company_id=session.get('id'))
        db.session.add(new_drive)
        db.session.commit()

        flash("Drive successfully created, waiting for admin approval", "info")
        return redirect(url_for('company.dashboard'))


@company_bp.route('/view_drive')
def view_drive():


    if not session.get('id') or session.get('type') != 'company':
        return redirect(url_for('index'))
    
    drive_id = request.args.get('drive_id')

    if not drive_id:
        print('lala land')
        return redirect(url_for('company.dashboard'))

    drive = Placement_Drive.query.filter(Placement_Drive.id==drive_id, Placement_Drive.company_id==session.get('id')).first()
    
    if not drive:
        print('lala land 22')
        return redirect(url_for('company.dashboard'))

    if drive and drive.status == 'pending':
        flash('Drive not approved. Contact admin', 'info')
        return redirect(url_for('company.dashboard'))



    company = Company.query.filter_by(id=session.get('id')).first()
    applications = Application.query.filter_by(drive_id=drive.id).all()
    
    return render_template('dashboard/company_drive.html', drive=drive, company=company, applications=applications)

@company_bp.route('/close_drive')
def close_drive():

    if not session.get('id') or session.get('type') != 'company':
        return redirect(url_for('index'))

    drive_id = request.args.get('drive_id')

    drive = Placement_Drive.query.filter(Placement_Drive.id==drive_id, Placement_Drive.company_id==session.get('id')).first()

    if not drive:
        flash('Invalid operation', "info")
        return redirect(url_for('company.dashboard'))

    if drive.status == 'pending':
        flash('Drive has not been approved by Admin', 'info')
        return redirect(url_for('company.dashboard'))

    if drive.status == 'closed':
        flash('Drive has already been closed!', 'info')
        return redirect(url_for('company.dashboard'))


    applications = Application.query.filter_by(drive_id=drive_id).all()

    for application in applications:
        if application.status != 'selected':
            application.status = 'rejected'
    

    drive.status = 'closed'
    db.session.commit()

    return redirect(url_for('company.dashboard'))



@company_bp.route('/update_application')
def update_application():

    if not session.get('id') or session.get('type') != 'company':
        return redirect(url_for('index'))
    
    application_id, status = request.args.get('application_id'), request.args.get('status')
    
    application = Application.query.filter_by(id=application_id).first()

    if not application:
        flash('Invalid operation', 'info')
        return redirect(url_for('company.dashboard'))

    drive = Placement_Drive.query.filter_by(id=application.drive_id).first()

    if not drive:
        flash('Invalid operation', 'info')
        return redirect(url_for('company.dashboard'))

    if drive.company_id != session.get('id'):
        flash('Illegal Operation', 'info')
        return redirect(url_for('company.dashboard'))
    
    if status not in ['shortlisted', 'selected', 'rejected']:
        flash("Invalid status", "info")
        return redirect(url_for('company.dashboard'))

    application.status = status

    db.session.commit()

    return redirect(url_for('company.view_drive', drive_id=application.drive_id))
