
import os
from pathlib import Path

from flask import (
    Flask,
    render_template,
    request,
    redirect,
    url_for,
    flash
)

from dotenv import load_dotenv
from backend.database import get_db_connection

# Load environment variables from backend/.env
env_path = Path(__file__).resolve().parent / ".env"
load_dotenv(env_path)


# Create Flask application
app = Flask(__name__)


# Secure Flask configuration
app.secret_key = os.getenv("FLASK_SECRET_KEY")

if not app.secret_key:
    raise RuntimeError("FLASK_SECRET_KEY is missing from environment variables")


# Home route
@app.route("/")
def home():
    return render_template("index.html")


# Display all students
@app.route("/students")
def students():

    connection = get_db_connection()

    if connection is None:
        flash("Unable to connect to the database.", "error")
        return render_template("students.html", students=[])

    cursor = None

    try:
        cursor = connection.cursor(dictionary=True)

        query = "SELECT * FROM students ORDER BY id DESC"
        cursor.execute(query)

        student_records = cursor.fetchall()

        return render_template(
            "students.html",
            students=student_records
        )

    except Exception as e:
        print("Error fetching students:", e)
        flash("Unable to load student records.", "error")
        return render_template("students.html", students=[])

    finally:
        if cursor is not None:
            cursor.close()

        connection.close()


# Add student route
@app.route("/add-student", methods=["GET", "POST"])
def add_student():

    if request.method == "POST":

        student_id = request.form.get("student_id", "").strip()
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip()
        phone = request.form.get("phone", "").strip()
        gender = request.form.get("gender", "").strip()
        dob = request.form.get("dob", "").strip()
        course = request.form.get("course", "").strip()
        address = request.form.get("address", "").strip()

        # Check empty fields
        if not all([
            student_id, name, email, phone,
            gender, dob, course, address
        ]):
            flash("Please fill in all fields.", "error")
            return redirect(url_for("add_student"))

        connection = get_db_connection()

        if connection is None:
            flash("Database connection failed.", "error")
            return redirect(url_for("add_student"))

        cursor = None

        try:
            cursor = connection.cursor()

            query = """
                INSERT INTO students
                (student_id, name, email, phone,
                 gender, dob, course, address)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
            """

            values = (
                student_id,
                name,
                email,
                phone,
                gender,
                dob,
                course,
                address
            )

            cursor.execute(query, values)
            connection.commit()

            flash("Student registered successfully!", "success")

        except Exception as e:
            connection.rollback()
            print("Error:", e)

            flash(
                "Could not register student. Check for duplicate ID or email.",
                "error"
            )

        finally:
            if cursor is not None:
                cursor.close()

            connection.close()

        return redirect(url_for("add_student"))

    return render_template("add-students.html")


if __name__ == "__main__":
    debug_mode = os.getenv("FLASK_DEBUG", "false").lower() == "true"

    app.run(debug=debug_mode)
