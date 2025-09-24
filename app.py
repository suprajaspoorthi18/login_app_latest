from flask import Flask, render_template, request, redirect, url_for, session
import os
from werkzeug.utils import secure_filename

app = Flask(__name__)
app.secret_key = os.environ.get("FLASK_SECRET", "dev-secret-change-me")

# Demo database of records
RECORDS = {
    "S123": {"student_name": "Alice Kumari", "university": "Example University"},
    "S456": {"student_name": "Bob Singh", "university": "Institute of Testing"},
}

UPLOAD_FOLDER = os.path.join(os.path.dirname(__file__), "uploads")
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER
app.config["MAX_CONTENT_LENGTH"] = 5 * 1024 * 1024

@app.route("/")
def index():
    return render_template("login.html")

@app.route("/login", methods=["POST"])
def login():
    username = request.form.get("username", "").strip()
    password = request.form.get("password", "").strip()
    if not username or not password:
        return render_template("login.html", error="Please enter both username and password.")
    session["logged_in"] = True
    session["user"] = username
    return redirect(url_for("verify"))

@app.route("/verify")
def verify():
    if not session.get("logged_in"):
        return redirect(url_for("index"))
    return render_template("verify.html", user=session.get("user"))

@app.route("/check_verification", methods=["POST"])
def check_verification():
    if not session.get("logged_in"):
        return redirect(url_for("index"))

    student_name = request.form.get("student_name", "").strip()
    student_id = request.form.get("student_id", "").strip()
    university = request.form.get("university", "").strip()

    f = request.files.get("document")
    filename = None
    if f and f.filename:
        filename = secure_filename(f.filename)
        f.save(os.path.join(app.config["UPLOAD_FOLDER"], filename))

    record = RECORDS.get(student_id)
    verified = False
    if record:
        if (record["student_name"].lower() == student_name.lower()
            and record["university"].lower() == university.lower()):
            verified = True

    return render_template("result.html",
        verified=verified,
        student_name=student_name,
        student_id=student_id,
        university=university,
        filename=filename)

@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("index"))

if __name__ == "__main__":
    app.run(debug=True)
