from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField, SelectField, SelectMultipleField
from wtforms.validators import DataRequired, Email, Length

class LoginForm(FlaskForm):
    email = StringField("Correo", validators=[DataRequired(), Email()])
    password = PasswordField("Contraseña", validators=[DataRequired(), Length(min=6)])
    submit = SubmitField("Ingresar")

class ChangePasswordForm(FlaskForm):
    password = PasswordField("Nueva contraseña", validators=[DataRequired(), Length(min=8)])
    submit = SubmitField("Actualizar")

class SubjectForm(FlaskForm):
    name = StringField("Nombre de la materia", validators=[DataRequired(), Length(min=2, max=120)])
    submit = SubmitField("Guardar")

class StudentForm(FlaskForm):
    fullname = StringField("Nombre completo", validators=[DataRequired(), Length(min=3, max=120)])
    email = StringField("Correo", validators=[DataRequired(), Email()])
    password = PasswordField("Contraseña", validators=[Length(min=8)])
    submit = SubmitField("Guardar")

class EnrollmentForm(FlaskForm):
    student_id = SelectField("Estudiante", coerce=int, validators=[DataRequired()])
    subject_ids = SelectMultipleField("Materias", coerce=int, validators=[DataRequired()])
    submit = SubmitField("Asignar")