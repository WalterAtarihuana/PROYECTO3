from flask import Blueprint, render_template, redirect, url_for, request, flash
from flask_login import login_required, current_user
from ..models import User, Subject, Enrollment
from ..forms import SubjectForm, StudentForm, EnrollmentForm
from .. import db

admin_bp = Blueprint("admin", __name__)

def admin_required(func):
    from functools import wraps
    @wraps(func)
    def wrapper(*args, **kwargs):
        if not current_user.is_authenticated or current_user.role != "admin":
            flash("No autorizado", "danger")
            return redirect(url_for("dashboard.home"))
        return func(*args, **kwargs)
    return wrapper

@admin_bp.route("/")
@login_required
@admin_required
def index():
    stats = {
        "students": User.query.filter_by(role="student").count(),
        "subjects": Subject.query.count(),
        "enrollments": Enrollment.query.count(),
    }
    return render_template("admin/index.html", stats=stats)

# ---- Subjects ----
@admin_bp.route("/subjects", methods=["GET", "POST"])
@login_required
@admin_required
def subjects():
    form = SubjectForm()
    if form.validate_on_submit():
        if Subject.query.filter_by(name=form.name.data.strip()).first():
            flash("La materia ya existe", "warning")
        else:
            Subject.create(form.name.data.strip())
            flash("Materia creada", "success")
        return redirect(url_for("admin.subjects"))
    subjects = Subject.query.order_by(Subject.name.asc()).all()
    return render_template("admin/subjects.html", form=form, subjects=subjects)

@admin_bp.route("/subjects/<int:sid>/delete", methods=["POST"])
@login_required
@admin_required
def subject_delete(sid):
    s = Subject.query.get_or_404(sid)
    db.session.delete(s)
    db.session.commit()
    flash("Materia eliminada", "success")
    return redirect(url_for("admin.subjects"))

# ---- Students ----
@admin_bp.route("/students", methods=["GET", "POST"])
@login_required
@admin_required
def students():
    form = StudentForm()
    if form.validate_on_submit():
        existing = User.query.filter_by(email=form.email.data.lower()).first()
        if existing:
            flash("Ese correo ya está registrado", "warning")
        else:
            user = User(fullname=form.fullname.data.strip(), email=form.email.data.lower(), role="student")
            if form.password.data:
                user.set_password(form.password.data)
            else:
                user.set_password("Temporal123!")
            db.session.add(user)
            db.session.commit()
            flash("Estudiante creado", "success")
        return redirect(url_for("admin.students"))
    students = User.query.filter_by(role="student").order_by(User.fullname.asc()).all()
    return render_template("admin/students.html", form=form, students=students)

@admin_bp.route("/students/<int:uid>/delete", methods=["POST"])
@login_required
@admin_required
def student_delete(uid):
    u = User.query.get_or_404(uid)
    if u.role == "admin":
        flash("No puedes eliminar administradores", "danger")
        return redirect(url_for("admin.students"))
    db.session.delete(u)
    db.session.commit()
    flash("Estudiante eliminado", "success")
    return redirect(url_for("admin.students"))

# ---- Enrollments ----
@admin_bp.route("/enroll", methods=["GET", "POST"])
@login_required
@admin_required
def enroll():
    form = EnrollmentForm()
    # populate choices
    form.student_id.choices = [(u.id, u.fullname) for u in User.query.filter_by(role="student").order_by(User.fullname.asc()).all()]
    form.subject_ids.choices = [(s.id, s.name) for s in Subject.query.order_by(Subject.name.asc()).all()]
    if form.validate_on_submit():
        student = User.query.get(form.student_id.data)
        # Clear current enrollments and add selected
        Enrollment.query.filter_by(user_id=student.id).delete()
        db.session.commit()
        for sid in form.subject_ids.data:
            db.session.add(Enrollment(user_id=student.id, subject_id=sid))
        db.session.commit()
        flash("Matrícula actualizada", "success")
        return redirect(url_for("admin.enroll"))
    return render_template("admin/enroll.html", form=form)

@admin_bp.route("/enrollments")
@login_required
@admin_required
def enrollments_list():
    data = []
    students = User.query.filter_by(role="student").order_by(User.fullname.asc()).all()
    for st in students:
        data.append({
            "student": st,
            "subjects": st.subjects
        })
    return render_template("admin/enrollments.html", data=data)