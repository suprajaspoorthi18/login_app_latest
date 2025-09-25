from flask import Flask, render_template, request, redirect, url_for, session

app = Flask(__name__)
app.secret_key = "mysecretkey"   # Needed for sessions

# ---------------------------
# Home / Login Route
# ---------------------------
@app.route("/", methods=["GET", "POST"])
@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        # Dummy login check (replace with real authentication later)
        if username == "admin" and password == "admin":
            session["user"] = username
            return redirect(url_for("verify"))
        else:
            return "Invalid credentials! Try again."

    return render_template("login.html")


# ---------------------------
# Logout Route
# ---------------------------
@app.route("/logout")
def logout():
    session.pop("user", None)
    return redirect(url_for("login"))


# ---------------------------
# Verify Route
# ---------------------------
@app.route("/verify", methods=["GET", "POST"])
def verify():
    if "user" not in session:   # must be logged in
        return redirect(url_for("login"))

    if request.method == "POST":
        student_name = request.form["student_name"]
        student_id = request.form["student_id"]
        college = request.form["college"]
        document = request.files["document"]

        # -------------------
        # Dummy Verification Logic
        # -------------------
        # For demo: if ID starts with "STU", we say Verified
        if student_id.startswith("STU"):
            status = "✅ Document Verified"
        else:
            status = "❌ Document Not Verified"

        return render_template(
            "result.html",
            student_name=student_name,
            student_id=student_id,
            college=college,
            status=status
        )

    return render_template("verify.html")


# ---------------------------
# Run App
# ---------------------------
if __name__ == "__main__":
    app.run(debug=True)
