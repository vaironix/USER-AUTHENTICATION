from flask import Blueprint, request, redirect, session
from models.user_model import create_user, get_user_by_email
from utils.security import hash_password, check_password

auth = Blueprint("auth", __name__)

@auth.route("/signup", methods=["POST"])
def signup():
    data = request.form
    if data["password"] != data["confirm_password"]:
        return "Passwords do not match"

    if get_user_by_email(data["email"]):
        return "Email already exists"

    hashed = hash_password(data["password"])
    create_user(data["first_name"], data["last_name"], data["email"], hashed)

    session["user"] = data["email"]
    return redirect("/home")

@auth.route("/login", methods=["POST"])
def login():
    data = request.form
    user = get_user_by_email(data["email"])

    if not user or not check_password(data["password"], user["password_hash"]):
        return "Invalid credentials"

    session["user"] = user["email"]
    return redirect("/home")

@auth.route("/logout")
def logout():
    session.clear()
    return redirect("/")
