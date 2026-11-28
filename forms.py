
from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField
from wtforms.validators import (
    DataRequired,
    Length,
    EqualTo,
    Email,
    Regexp
)

from wtforms import (
    StringField,
    PasswordField,
    SubmitField,
    EmailField
)

from wtforms import FloatField
from wtforms.validators import Optional, NumberRange

from wtforms.validators import Regexp

# Convert the first name to uppercase
def uppercase_name(value):
    if value:
        return value.strip().upper()
    return value


# Remove unnecessary spaces from matric number
def clean_matric_no(value):
    if value:
        return value.strip().upper()
    return value


class StudentRegistrationForm(FlaskForm):

    first_name = StringField(
        "First Name",
        filters=[uppercase_name],
        validators=[
            DataRequired(message="First name is required."),
            Length(
                min=2,
                max=50,
                message="First name must be between 2 and 50 characters."
            )
        ]
    )

    matric_no = StringField(
        "Matriculation Number",
        filters=[clean_matric_no],
        validators=[
            DataRequired(message="Matriculation number is required."),
            Length(
                min=3,
                max=30,
                message="Matriculation number must be between 3 and 30 characters."
            ),
            Regexp(
            r"^[0-9]+$",
            message="Matriculation number must contain digits only."
        )
        ]
    )

    password = PasswordField(
        "Password",
        validators=[
            DataRequired(message="Please create a password."),
            Length(
                min=8,
                message="Password must contain at least 8 characters."
            )
        ]
    )

    confirm_password = PasswordField(
        "Confirm Password",
        validators=[
            DataRequired(message="Please confirm your password."),
            EqualTo(
                "password",
                message="Passwords do not match."
            )
        ]
    )

    submit = SubmitField("Create Account")




class StudentLoginForm(FlaskForm):

    matric_no = StringField(
        "Matriculation Number",
        filters=[clean_matric_no],
        validators=[
            DataRequired(message="Enter your matriculation number.")
        ]
    )

    password = PasswordField(
        "Password",
        validators=[
            DataRequired(message="Enter your password.")
        ]
    )

    submit = SubmitField("Login")




class AdminLoginForm(FlaskForm):

    # email = EmailField(
    #     "Email Address",
    #     validators=[
    #         DataRequired(message="Email address is required.")
    #     ]
    # )


    email = EmailField(
    "Email Address",
    validators=[
        DataRequired(message="Email address is required."),
        Email(message="Enter a valid email address.")
       ]
    )
    
    password = PasswordField(
        "Password",
        validators=[
            DataRequired(message="Password is required.")
        ]
    )

    submit = SubmitField("Admin Login")



class AdminStudentEditForm(FlaskForm):

    course = StringField(
        "Course",
        validators=[
            DataRequired(message="Please enter a course.")
        ]
    )

    score = FloatField(
        "Score",
        validators=[
            Optional(),
            NumberRange(
                min=0,
                max=100,
                message="Score must be between 0 and 100."
            )
        ]
    )

    submit = SubmitField("Save Changes")



class AdminAddStudentForm(FlaskForm):

    first_name = StringField(
        "First Name",
        filters=[uppercase_name],
        validators=[
            DataRequired(message="First name is required."),
            Length(min=2, max=50)
        ]
    )

    matric_no = StringField(
        "Matriculation Number",
        filters=[clean_matric_no],
        validators=[
            DataRequired(message="Matriculation number is required."),
            Length(min=1, max=30),
            Regexp(
                r"^[0-9]+$",
                message="Matriculation number must contain digits only."
            )
        ]
    )

    course = StringField(
        "Course",
        validators=[
            DataRequired(message="Course is required.")
        ]
    )

    password = PasswordField(
        "Student Password",
        validators=[
            DataRequired(message="Password is required."),
            Length(
                min=8,
                message="Password must contain at least 8 characters."
            )
        ]
    )

    confirm_password = PasswordField(
        "Confirm Password",
        validators=[
            DataRequired(),
            EqualTo(
                "password",
                message="Passwords must match."
            )
        ]
    )

    submit = SubmitField("Create Student Account")



class DeleteStudentForm(FlaskForm):

    submit = SubmitField("Delete Student Account")



