from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.orm import DeclarativeBase
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import ForeignKey, String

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

    id:Mapped[int] = mapped_column(primary_key=True, autoincrement=True, unique=True)
    roll:Mapped[str] = mapped_column(unique=True)
    name:Mapped[str] = mapped_column(String(60), nullable=False)
    branch:Mapped[str] = mapped_column(nullable=False)
    year:Mapped[str] = mapped_column(nullable=False)
    password:Mapped[str] = mapped_column(nullable=False)
    contact:Mapped[str] = mapped_column(nullable=False)


class Company(db.Model):


    __tablename__ = "company"

    id:Mapped[int] = mapped_column(primary_key=True, unique=True, autoincrement=True)
    username:Mapped[str] = mapped_column(unique=True, nullable=False)
    password:Mapped[str] = mapped_column(nullable=False)
    company_name:Mapped[str] = mapped_column(unique=True, nullable=False)
    description:Mapped[str] = mapped_column(nullable=False)
    website:Mapped[str] = mapped_column(unique=True, nullable=False)
    hr_name:Mapped[str] = mapped_column(nullable=False)
    hr_mobile:Mapped[str] = mapped_column(nullable=False, unique=True)
    approval_status:Mapped[str] = mapped_column(nullable=False)

class Status(db.Model):


    __tablename__ = "status"

    id:Mapped[int] = mapped_column(primary_key=True, autoincrement=True, nullable=False, unique=True)
    value:Mapped[str] = mapped_column(nullable=False, unique=True)

class Placement_Drive(db.Model):


    __tablename__ = "placement_drive"

    id:Mapped[int] = mapped_column(primary_key=True, autoincrement=True, unique=True)
    company_id:Mapped[int] = mapped_column(ForeignKey("company.id"), nullable=False)
    job_title:Mapped[str] = mapped_column(nullable=False)
    job_description:Mapped[str] = mapped_column(nullable=False)
    eligibility:Mapped[str] = mapped_column(nullable=False)
    deadline:Mapped[str] = mapped_column(nullable=False)
    status:Mapped[int] = mapped_column(ForeignKey("status.id"),nullable=False)

class Application(db.Model):
    

    __tablename__ = "application"

    id:Mapped[int] = mapped_column(primary_key=True, unique=True, autoincrement=True)
    student_id:Mapped[int] = mapped_column(ForeignKey("student.id"), nullable=False)
    drive_id:Mapped[int]   = mapped_column(ForeignKey("placement_drive.id"), nullable=False)
    application_date:Mapped[str] = mapped_column(nullable=False)
    status:Mapped[int] = mapped_column(ForeignKey("status.id"))



