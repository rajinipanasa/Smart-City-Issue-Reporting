from flask import Flask, render_template, request
import sqlite3
import uuid
import smtplib
from email.message import EmailMessage
import os

app = Flask(__name__)

# ----------------------------
# DATABASE
# ----------------------------
def init_db():
    conn = sqlite3.connect("database.db")
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS issues (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            city TEXT,
            area TEXT,
            street TEXT,
            issue TEXT,
            ref_id TEXT
        )
    """)
    conn.commit()
    conn.close()


# ----------------------------
# EMAIL FUNCTION
# ----------------------------
def send_email(receiver_email, ref_id):
    try:
        msg = EmailMessage()
        msg.set_content(f"""
Hello,

Your issue has been successfully submitted.

Reference ID: {ref_id}

Thank you for helping improve the city.

Smart City Issue Reporting System
""")

        msg["Subject"] = "Smart City Issue Confirmation"
        msg["From"] = "rajini1788@gmail.com"
        msg["To"] = receiver_email

        with smtplib.SMTP("smtp.gmail.com", 587) as server:
            server.starttls()
            server.login(
                "rajini1788@gmail.com",
                os.getenv("EMAIL_APP_PASSWORD")
            )
            server.send_message(msg)

        return True

    except Exception as e:
        print("Email Error:", e)
        return False


# ----------------------------
# MAIN ROUTE
# ----------------------------
@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        city = request.form["city"]
        area = request.form["area"]
        street = request.form["street"]
        issue = request.form["issue"]
        email = request.form["email"]

        ref_id = str(uuid.uuid4())[:8]

        # Save to DB
        conn = sqlite3.connect("database.db")
        cur = conn.cursor()
        cur.execute(
            "INSERT INTO issues (city, area, street, issue, ref_id) VALUES (?, ?, ?, ?, ?)",
            (city, area, street, issue, ref_id)
        )
        conn.commit()
        conn.close()

        # Send email
        email_status = send_email(email, ref_id)

        if email_status:
            message = "Email sent successfully!"
        else:
            message = "Email could not be sent (network issue)."

        return f"""
        <h2>Issue Submitted Successfully</h2>
        <p><b>Reference ID:</b> {ref_id}</p>
        <p>{message}</p>
        <a href="/">Go Back</a>
        """

    return render_template("index.html")


# ----------------------------
# RUN APP
# ----------------------------
if __name__ == "__main__":
    init_db()
    app.run(debug=True)
