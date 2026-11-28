


## STARTTING HERE 


import os
import csv
from pathlib import Path

from dotenv import load_dotenv

from sqlalchemy import or_

from flask import (
    Flask,
    render_template,
    flash,
    redirect,
    url_for,
    request
)


from forms import (
    StudentRegistrationForm,
    StudentLoginForm,
    AdminLoginForm,
    AdminStudentEditForm,
    AdminAddStudentForm,
    DeleteStudentForm
)

from flask_login import (
    login_user,
    logout_user,
    login_required,
    current_user
)



from extensions import db, migrate, login_manager
from models import User, Student

from flask_login import login_user, login_required, current_user

from sqlalchemy.exc import IntegrityError

from flask_login import login_user, login_required, current_user
from sqlalchemy.exc import IntegrityError
from flask import abort

from flask_login import login_required, current_user
from flask import abort
from forms import AdminStudentEditForm

# =====================================
# 1. PROJECT CONFIGURATION
# =====================================

BASE_DIR = Path(__file__).resolve().parent

DATA_DIR = BASE_DIR / "data"

STUDENTS_FILE = DATA_DIR / "students.csv"

FIELDNAMES = ["name", "email", "matric_no", "course", "score"]


# =====================================
# 2. FLASK APPLICATION SETUP
# =====================================

load_dotenv()

app = Flask(__name__)

app.config["SECRET_KEY"] = os.getenv("SECRET_KEY")

if not app.config["SECRET_KEY"]:
    raise RuntimeError("SECRET_KEY is missing from your .env file")

app.config["SQLALCHEMY_DATABASE_URI"] = os.getenv("DATABASE_URL")
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

if not app.config["SQLALCHEMY_DATABASE_URI"]:
    raise RuntimeError("DATABASE_URL is missing from your .env file")

db.init_app(app)
migrate.init_app(app, db)

login_manager.init_app(app)
login_manager.login_view = "student_login"


@login_manager.user_loader
def load_user(user_id):
    return db.session.get(User, int(user_id))








# =====================================
# PUBLIC HOMEPAGE
# =====================================

@app.route("/")
def home():
    return render_template("about.html")



# =====================================
# 5. HOME PAGE
# =====================================
@app.route("/about")
def about():
    return redirect(url_for("home"))





# 7. STUDENT REGISTRATION


@app.route("/student/register", methods=["GET", "POST"])
def student_register():

    form = StudentRegistrationForm()

    if form.validate_on_submit():

        first_name = form.first_name.data
        matric_no = form.matric_no.data
        password = form.password.data

        # Check whether this matric number already exists
        existing_student = User.query.filter_by(
            matric_no=matric_no
        ).first()

        if existing_student:
            flash(
                "This matriculation number is already registered.",
                "danger"
            )

            return render_template(
                "student_register.html",
                form=form
            )

        # Create the student's user account
        new_user = User(
            matric_no=matric_no,
            role="student",
            is_active=True
        )

        # Hash the password before saving it
        new_user.set_password(password)

        # Create the student's academic profile
        new_student = Student(
            first_name=first_name,
            user=new_user
        )

        try:
            db.session.add(new_user)
            db.session.add(new_student)

            db.session.commit()

            # Log the student in immediately
            login_user(new_user)

            flash(
                f"Welcome to CampusFlow, {first_name}!",
                "success"
            )

            return redirect(url_for("student_dashboard"))

        except IntegrityError:
            db.session.rollback()

            flash(
                "This matriculation number is already registered.",
                "danger"
            )

    return render_template(
        "student_register.html",
        form=form
    )



@app.route("/student/login", methods=["GET", "POST"])
def student_login():

    form = StudentLoginForm()

    if form.validate_on_submit():

        matric_no = form.matric_no.data
        password = form.password.data

        # Find the account using the matriculation number
        user = User.query.filter_by(
            matric_no=matric_no
        ).first()

        # Verify that the account exists and the password is correct
        if (
            user is None
            or user.role != "student"
            or not user.check_password(password)
        ):
            flash(
                "Invalid matriculation number or password.",
                "danger"
            )

            return render_template(
                "student_login.html",
                form=form
            )

        # Check whether the account is active
        if not user.is_active:
            flash(
                "This account is currently inactive.",
                "danger"
            )

            return render_template(
                "student_login.html",
                form=form
            )

        # Log the student in
        login_user(user)

        flash(
            "Login successful. Welcome back!",
            "success"
        )

        return redirect(url_for("student_dashboard"))

    return render_template(
        "student_login.html",
        form=form
    )

@app.route("/student/dashboard")
@login_required
def student_dashboard():

    if current_user.role != "student":
        flash(
            "You are not authorized to access this page.",
            "danger"
        )

        return redirect(url_for("home"))

    student = current_user.student

    if student is None:
        flash(
            "Student profile not found. Please contact the administrator.",
            "danger"
        )

        return redirect(url_for("home"))

    return render_template(
        "student_dashboard.html",
        student=student
    )




# from getpass import getpass
# from note_manager import app
# from extensions import db
# from models import User

# with app.app_context():

#     email = input("Enter admin email: ").strip().lower()

#     password = getpass("Enter admin password: ")
#     confirm_password = getpass("Confirm admin password: ")

#     if password != confirm_password:
#         print("Passwords do not match.")

#     elif User.query.filter_by(email=email).first():
#         print("An account with this email already exists.")

#     else:
#         admin = User(
#             email=email,
#             role="admin",
#             is_active=True
#         )

#         admin.set_password(password)

#         db.session.add(admin)
#         db.session.commit()

#         print("Admin account created successfully!")

# exit()




@app.route("/admin/login", methods=["GET", "POST"])
def admin_login():

    form = AdminLoginForm()

    if form.validate_on_submit():

        email = form.email.data.strip().lower()
        password = form.password.data

        user = User.query.filter_by(
            email=email
        ).first()

        if (
            user is None
            or user.role != "admin"
            or not user.check_password(password)
        ):
            flash(
                "Invalid email address or password.",
                "danger"
            )

            return render_template(
                "admin_login.html",
                form=form
            )

        if not user.is_active:
            flash(
                "This admin account is inactive.",
                "danger"
            )

            return render_template(
                "admin_login.html",
                form=form
            )

        login_user(user)

        flash(
            "Welcome to the admin dashboard.",
            "success"
        )

        return redirect(url_for("admin_dashboard"))

    return render_template(
        "admin_login.html",
        form=form
    )






@app.route("/admin/dashboard")
@login_required
def admin_dashboard():

    # Only administrators can access this dashboard
    if current_user.role != "admin":
        flash("You are not authorized to access this page.", "danger")
        return redirect(url_for("student_dashboard"))

    # Get search term from URL
    search_query = request.args.get("q", "").strip()

    # Start database query
    students_query = Student.query.join(User)

    # Search by first name or matriculation number
    if search_query:
        search_pattern = f"%{search_query}%"

        students_query = students_query.filter(
            or_(
                Student.first_name.ilike(search_pattern),
                User.matric_no.ilike(search_pattern)
            )
        )

    # Get matching students from Supabase
    students = students_query.order_by(
        Student.first_name.asc()
    ).all()

    # Count every registered student, not just search results
    total_students = Student.query.count()

    # Only include students who have been assigned a score
    scored_students = [
        student for student in students
        if student.score is not None
    ]

    # Calculate performance statistics safely
    passed_students = sum(
        1 for student in scored_students
        if student.score >= 70
    )

    needs_improvement = sum(
        1 for student in scored_students
        if student.score < 70
    )

    average_score = (
        round(
            sum(student.score for student in scored_students)
            / len(scored_students),
            1
        )
        if scored_students else 0
    )

    return render_template(
        "admin_dashboard.html",
        students=students,
        total_students=total_students,
        passed_students=passed_students,
        needs_improvement=needs_improvement,
        average_score=average_score,
        search_query=search_query
    )



@app.route("/admin/students/add", methods=["GET", "POST"])
@login_required
def add_student():

    if current_user.role != "admin":
        flash("You are not authorized to add students.", "danger")
        return redirect(url_for("student_dashboard"))

    form = AdminAddStudentForm()

    if form.validate_on_submit():

        first_name = form.first_name.data
        matric_no = form.matric_no.data
        password = form.password.data
        course = form.course.data.strip()

        # Check whether this matric number already exists
        existing_user = User.query.filter_by(
            matric_no=matric_no
        ).first()

        if existing_user:
            flash(
                "This matriculation number is already registered.",
                "danger"
            )
            return render_template(
                "admin_add_student.html",
                form=form
            )

        # Create the student's login account
        new_user = User(
            matric_no=matric_no,
            role="student",
            is_active=True
        )

        new_user.set_password(password)

        # Create the student's academic profile
        new_student = Student(
            first_name=first_name,
            course=course,
            user=new_user
        )

        try:
            db.session.add(new_user)
            db.session.add(new_student)
            db.session.commit()

            flash(
                f"Student {first_name} was added successfully.",
                "success"
            )

            return redirect(url_for("admin_dashboard"))

        except IntegrityError:
            db.session.rollback()

            flash(
                "This matriculation number is already registered.",
                "danger"
            )

    return render_template(
        "admin_add_student.html",
        form=form
    )




@app.route("/admin/students/<int:student_id>/edit", methods=["GET", "POST"])
@login_required
def edit_student(student_id):

    if current_user.role != "admin":
        flash("You are not authorized to edit student records.", "danger")
        return redirect(url_for("student_dashboard"))

    student = db.session.get(Student, student_id)

    if student is None:
        abort(404)

    form = AdminStudentEditForm(obj=student)

    if form.validate_on_submit():

        student.course = form.course.data.strip()
        student.score = form.score.data

        db.session.commit()

        flash(
            f"{student.first_name}'s academic record was updated successfully.",
            "success"
        )

        return redirect(url_for("admin_dashboard"))

    return render_template(
        "edit_student.html",
        form=form,
        student=student
    )




@app.route("/admin/students/<int:student_id>")
@login_required
def admin_student_profile(student_id):

    if current_user.role != "admin":
        flash("You are not authorized to view this page.", "danger")
        return redirect(url_for("student_dashboard"))

    student = db.session.get(Student, student_id)

    if student is None:
        abort(404)

    delete_form = DeleteStudentForm()

    return render_template(
        "admin_student_profile.html",
        student=student,
        delete_form=delete_form
    )





@app.route(
    "/admin/students/<int:student_id>/delete",
    methods=["POST"]
)
@login_required
def delete_student(student_id):

    if current_user.role != "admin":
        flash("You are not authorized to delete students.", "danger")
        return redirect(url_for("student_dashboard"))

    student = db.session.get(Student, student_id)

    if student is None:
        abort(404)

    form = DeleteStudentForm()

    if form.validate_on_submit():

        first_name = student.first_name

        db.session.delete(student.user)
        db.session.commit()

        flash(
            f"{first_name}'s student account was deleted successfully.",
            "success"
        )

    else:
        flash("Invalid request. Please try again.", "danger")

    return redirect(url_for("admin_dashboard"))







@app.route("/logout")
@login_required
def logout():

    logout_user()

    flash(
        "You have successfully logged out.",
        "success"
    )

    return redirect(url_for("student_login"))







# app.config["SQLALCHEMY_DATABASE_URI"] = os.getenv("DATABASE_URL")

# if not app.config["SQLALCHEMY_DATABASE_URI"]:
#     raise RuntimeError("DATABASE_URL is missing from your .env file")

# app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

# db.init_app(app)

# migrate.init_app(app, db)

# login_manager.init_app(app)

# login_manager.login_view = "student_login"


# @login_manager.user_loader
# def load_user(user_id):
#     return db.session.get(User, int(user_id))



# 8. RUN APPLICATION

if __name__ == "__main__":
    app.run(debug=True)
