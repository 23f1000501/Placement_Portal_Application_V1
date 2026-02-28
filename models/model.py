from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.orm import DeclarativeBase
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import ForeignKey, String, UniqueConstraint

class Base(DeclarativeBase):
    pass

db = SQLAlchemy(model_class=Base)

class Admin(db.Model):
    __tablename__ = "admin"
    
    id:Mapped[int] = mapped_column(primary_key=True, autoincrement=True, unique=True)
    username:Mapped[str] = mapped_column(unique=True, nullable=False)
    password:Mapped[str] = mapped_column(nullable=False)

class Student(db.Model):


    __tablename__ = "student"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    roll: Mapped[str] = mapped_column(unique=True)
    name: Mapped[str] = mapped_column(String(60), nullable=False)
    branch: Mapped[str] = mapped_column(nullable=False)
    year: Mapped[str] = mapped_column(nullable=False)
    password: Mapped[str] = mapped_column(nullable=False)
    contact: Mapped[str] = mapped_column(nullable=False, unique=True)
    resume: Mapped[str] = mapped_column(nullable=True)
    is_active: Mapped[bool] = mapped_column(default=True)

    applications = db.relationship("Application", backref="student", cascade="all, delete")

class Company(db.Model):


    __tablename__ = "company"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    username: Mapped[str] = mapped_column(unique=True, nullable=False)
    password: Mapped[str] = mapped_column(nullable=False)
    company_name: Mapped[str] = mapped_column(unique=True, nullable=False)
    description: Mapped[str] = mapped_column(nullable=False)
    website: Mapped[str] = mapped_column(unique=True, nullable=False)
    hr_name: Mapped[str] = mapped_column(nullable=False)
    hr_mobile: Mapped[str] = mapped_column(nullable=False, unique=True)

    approval_status: Mapped[bool] = mapped_column(default=False)
    is_active: Mapped[bool] = mapped_column(default=True)

    placement_drives = db.relationship("Placement_Drive", backref="company", cascade="all, delete")


class Placement_Drive(db.Model):


    __tablename__ = "placement_drive"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    company_id: Mapped[int] = mapped_column(ForeignKey("company.id"), nullable=False)
    job_title: Mapped[str] = mapped_column(nullable=False)
    job_description: Mapped[str] = mapped_column(nullable=False)
    eligibility: Mapped[str] = mapped_column(nullable=False)
    deadline: Mapped[str] = mapped_column(nullable=False)

    status: Mapped[str] = mapped_column(nullable=False)  # pending/approved/closed

    applications = db.relationship("Application", backref="placement_drive", cascade="all, delete")


class Application(db.Model):
    

    __tablename__ = "application"

    __table_args__= (
            UniqueConstraint('student_id', 'drive_id', name='unique_student_drive'),
            )

    id:Mapped[int] = mapped_column(primary_key=True, unique=True, autoincrement=True)
    student_id:Mapped[int] = mapped_column(ForeignKey("student.id"), nullable=False)
    drive_id:Mapped[int]   = mapped_column(ForeignKey("placement_drive.id"), nullable=False)
    application_date:Mapped[str] = mapped_column(nullable=False)
    status:Mapped[str] = mapped_column(nullable=False)




