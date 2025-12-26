from flask import Flask, render_template, redirect, session
from auth.auth_routes import auth
from utils.security import bcrypt
from config import SECRET_KEY

app = Flask(__name__, template_folder="../frontend/templates",
            static_folder="../frontend/static")

app.secret_key = SECRET_KEY
bcrypt.init_app(app)

app.register_blueprint(auth)

@app.route("/")
def login_page():
    return render_template("login.html")

@app.route("/signup")
def signup_page():
    return render_template("signup.html")

@app.route("/home")
def home():
    if "user" not in session:
        return redirect("/")
    return render_template("home.html")

if __name__ == "__main__":
    app.run(debug=True)
