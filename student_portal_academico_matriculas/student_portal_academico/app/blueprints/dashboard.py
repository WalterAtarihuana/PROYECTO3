from flask import Blueprint, render_template, redirect, url_for
from flask_login import login_required, current_user

dashboard_bp = Blueprint("dashboard", __name__, url_prefix="/app")

@dashboard_bp.route("/")
@login_required
def home():
    if current_user.role == "admin":
        return render_template("dashboard_admin.html")
    else:
        return render_template("dashboard_student.html", subjects=current_user.subjects)