from flask import Flask, render_template, request, redirect, flash, url_for
import os, smtplib, ssl

app = Flask(__name__)
app.secret_key = os.environ.get("FLASK_SECRET", "replace-this-with-a-secret-key")

# Site metadata and user content
SITE = {
    "name": "Dnyanesh Paygude",
    "tagline": "Data Scientist and Web Developer with a focus on building intelligent web applications that harness the power of data, automation, and modern web technologies to drive innovation.",
    "education": "Pursuing B.E. in Computer Engineering, Savitribai Phule Pune University (2026 batch)",
    "skills": ["HTML", "CSS", "JavaScript", "Flask", "Python", "Pandas", "NumPy", "Matplotlib", "Seaborn", "AI-ML"],
    "projects": [
        {
            "title": "Customer Segmentation",
            "desc": "Segments customers using K-Means on Annual Income and Spending Score for targeted marketing.",
            "link": "https://github.com/dnyaneshpaygude/Customer-Segmentation"
        },
        {
            "title": "House Pricing",
            "desc": "Machine learning pipeline to predict California housing prices using regression algorithms.",
            "link": "https://github.com/dnyaneshpaygude/California-Housing-Prices"
        },
        {
            "title": "Tic-tac-toe",
            "desc": "A simple two-player Tic-Tac-Toe game implemented for learning and UI practice.",
            "link": "https://github.com/dnyaneshpaygude/Tic-tac-toe-project-"
        }
    ],
    "social": {
        "linkedin": "https://www.linkedin.com/in/dnyanesh-paygude-2b09a52ba",
        "github": "https://github.com/dnyaneshpaygude",
        "email": "paygudednyanesh13@gmail.com",
        "instagram": "https://www.instagram.com/mauli_paygude13",
        "phone": "+91-9359123392"
    }
}

@app.route("/")
def index():
    return render_template("index.html", SITE=SITE)

@app.route("/send-message", methods=["POST"])
def send_message():
    # Contact form handler that sends an email using SMTP (SSL)
    name = request.form.get("name", "").strip()
    email = request.form.get("email", "").strip()
    message = request.form.get("message", "").strip()
    if not name or not email or not message:
        flash("Please fill in all fields.", "error")
        return redirect(url_for("index") + "#contact")

    # Load SMTP configuration from environment variables
    SMTP_SERVER = os.environ.get("SMTP_SERVER")
    SMTP_PORT = int(os.environ.get("SMTP_PORT", 465))
    SMTP_EMAIL = os.environ.get("SMTP_EMAIL")
    SMTP_PASSWORD = os.environ.get("SMTP_PASSWORD")
    RECEIVER_EMAIL = os.environ.get("RECEIVER_EMAIL", SMTP_EMAIL)

    if not (SMTP_SERVER and SMTP_EMAIL and SMTP_PASSWORD):
        flash("Email not sent — SMTP is not configured on the server. Please set SMTP_SERVER, SMTP_EMAIL, and SMTP_PASSWORD environment variables.", "error")
        return redirect(url_for("index") + "#contact")

    # Compose email
    subject = f"Portfolio Contact from {name} <{email}>".format(name=name, email=email)
    body = f"Name: {name}\nEmail: {email}\n\nMessage:\n{message}".format(name=name, email=email, message=message)
    email_text = f"Subject: {subject}\n\n{body}".format(subject=subject, body=body)

    try:
        context = ssl.create_default_context()
        with smtplib.SMTP_SSL(SMTP_SERVER, SMTP_PORT, context=context) as server:
            server.login(SMTP_EMAIL, SMTP_PASSWORD)
            server.sendmail(SMTP_EMAIL, RECEIVER_EMAIL, email_text.encode('utf-8'))
        flash("Message sent successfully — thank you!", "success")
    except Exception as e:
        print("SMTP send error:", e)
        flash("Failed to send message. Check server logs and SMTP settings.", "error")

    return redirect(url_for("index") + "#contact")

if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)
