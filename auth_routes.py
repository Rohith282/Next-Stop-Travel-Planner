from flask import Blueprint, render_template, request, redirect, session
from database.mongodb import users_collection

auth_bp = Blueprint("auth_bp", __name__)


# LOGIN ROUTE
@auth_bp.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        email = request.form["email"]
        password = request.form["password"]

        user = users_collection.find_one({
            "email": email,
            "password": password
        })

        if user:
            session["user"] = email
            return redirect("/")

        return "Invalid email or password"

    return render_template("login.html")


# REGISTER ROUTE
@auth_bp.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        name = request.form["name"]
        email = request.form["email"]
        password = request.form["password"]

        # check if user already exists
        existing_user = users_collection.find_one({"email": email})

        if existing_user:
            return "User already exists. Please login."

        users_collection.insert_one({
            "name": name,
            "email": email,
            "password": password
        })

        return redirect("/login")

    # IMPORTANT: your file name is signup.html
    return render_template("signup.html")


# LOGOUT ROUTE
@auth_bp.route("/logout")
def logout():
    session.pop("user", None)
    return redirect("/login")

