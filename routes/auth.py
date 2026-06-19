from flask import Blueprint
from flask import render_template
from flask import request
from flask import redirect
from flask import url_for

from models.user import User
from models.user import db

auth_bp = Blueprint("auth", __name__)

@auth_bp.route("/login")
def login():
    return render_template("login.html")

@auth_bp.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        username = request.form["username"]
        email = request.form["email"]
        password = request.form["password"]

        user = User(
            username=username,
            email=email,
            password=password
        )

        db.session.add(user)
        db.session.commit()

        return redirect(url_for("dashboard.dashboard"))

    return render_template("register.html")