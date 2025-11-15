
Dnyanesh Paygude — Flask Portfolio
=================================

How to run locally
------------------
1. Create a Python virtual environment:
   python -m venv venv
   source venv/bin/activate    # macOS / Linux
   venv\Scripts\activate     # Windows

2. Install requirements:
   pip install -r requirements.txt

3. (Optional) Set environment variables (recommended):
   FLASK_SECRET   - a secret key for Flask sessions
   SMTP_SERVER    - e.g. smtp.gmail.com
   SMTP_PORT      - e.g. 465
   SMTP_EMAIL     - your SMTP login email (sender)
   SMTP_PASSWORD  - your SMTP email password or app-specific password
   RECEIVER_EMAIL - (optional) where contact-form messages will be sent; defaults to SMTP_EMAIL

   On Linux/macOS (example for Gmail with app password):
   export SMTP_SERVER="smtp.gmail.com"
   export SMTP_PORT="465"
   export SMTP_EMAIL="you@example.com"
   export SMTP_PASSWORD="your-app-password"
   export RECEIVER_EMAIL="you@example.com"

4. Run the app:
   python app.py
   Then open http://127.0.0.1:5000 in your browser.

Security note:
- For Gmail, you should create an "app password" (if you have 2FA) and use that as SMTP_PASSWORD.
- Never commit your real SMTP_PASSWORD to public repos. Use environment variables or a secrets manager.

Customize:
- Edit the SITE dictionary in app.py to change text, projects, or social links.
