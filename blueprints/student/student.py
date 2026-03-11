from flask import Blueprint, redirect, render_template, request, url_for, flash, session
from models.model import *
from sqlalchemy.exc import IntegrityError

student_bp = Blueprint('student', __name__, url_prefix='/student')

@student_bp.route('/')
def dashboard():

    if not session.get('id') or session.get('type') != 'student':
        flash('Illegal operation and IP Address has been logged. Admin will be notified!', 'info')
        return redirect(url_for('index'))

    student = Student.query.filter_by(id=session.get('id')).first()

    if not student:
        flash('Illegal operation and IP Address has been logged. Admin will be notified!', 'info')
        return redirect(url_for('index'))

    drives = Placement_Drive.query.filter_by(status='approved').all()

    applications = Application.query.filter_by(student_id=student.id).all()

    return render_template('dashboard/student.html', student=student, drives=drives, applications=applications)

@student_bp.route('/apply', methods=['GET'])
def apply():

    if not session.get('id') or session.get('type') != 'student':
        flash('1. Illegal operation and IP Address has been logged. Admin will be notified!', 'info')
        return redirect(url_for('index'))

    student = Student.query.filter_by(id=session.get('id')).first()

    if not student or not request.args.get('drive_id'):
        flash('2. Illegal operation and IP Address has been logged. Admin will be notified!', 'info')
        return redirect(url_for('index'))

    if request.method == 'GET':
        
        from datetime import date

        drive = Placement_Drive.query.filter_by(id=request.args.get('drive_id', type=int), status='approved').first()

        if not drive or drive.status == 'closed' or drive.status == 'pending':
            flash('Drive not availiable', 'info')
            return redirect(url_for('index'))

        new_application = Application(student_id=session.get('id'), drive_id=request.args.get('drive_id'), application_date=str(date.today()), status='applied')
        
        try:

            db.session.add(new_application)
            db.session.commit()
            flash('Application Submitted!', 'info')
        except IntegrityError:
            db.session.rollback()
            flash('You have already applied to this placement drive', 'info')


        return redirect(url_for('student.dashboard'))
    else:
        flash('3. Illegal operation and IP Address has been logged. Admin will be notified!', 'info')
        return redirect(url_for('index'))

