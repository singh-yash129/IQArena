import pyotp
import qrcode
import io
from backend.models import User
from backend.extensions import db
from flask import jsonify, send_file

def generate_totp_secret(user_id):
    user = User.query.get(user_id)
    if not user:
        return jsonify({"error": "User not found"}), 404

    if user.totp_secret:  # If already exists, return the same secret
        secret = user.totp_secret
    else:
        secret = pyotp.random_base32()
        user.totp_secret = secret
        db.session.commit()

    # Generate a QR Code for Google Authenticator
    otp_uri = pyotp.totp.TOTP(secret).provisioning_uri(user.email, issuer_name="QuizMaster")
    qr = qrcode.make(otp_uri)

    # Convert QR Code to an image response
    img_io = io.BytesIO()
    qr.save(img_io, format="PNG")
    img_io.seek(0)

    return send_file(img_io, mimetype="image/png")


def verify_totp(user_id, otp_code):
    user = User.query.get(user_id)
    if not user or not user.totp_secret:
        return jsonify({"error": "User not found or 2FA not enabled"}), 404

    totp = pyotp.TOTP(user.totp_secret)
    if totp.verify(otp_code):
        return True  # OTP is valid
    return False  # OTP is invalid




## login via Linkedin Github Google Facebook 
from flask import redirect, url_for, session, request, jsonify
from flask_dance.contrib.linkedin import make_linkedin_blueprint, linkedin
from flask_dance.contrib.github import make_github_blueprint, github
from flask_dance.contrib.google import make_google_blueprint, google
from flask_dance.contrib.facebook import make_facebook_blueprint, facebook
from backend.models import User
from backend.extensions import db
from flask import current_app as app
from flask_login import login_user
import os
from sqlalchemy.exc import IntegrityError
from sqlalchemy import or_
from werkzeug.security import generate_password_hash
import random
import string
from datetime import datetime
from backend.config import Config
from flask_jwt_extended import jwt_required, get_jwt_identity,create_access_token,create_refresh_token


# Helper function to create a random password
def random_password(length=12):
    chars = string.ascii_letters + string.digits
    return ''.join(random.choice(chars) for _ in range(length))

# Social login blueprints
linkedin_bp = make_linkedin_blueprint(
    client_id=Config.LINKEDIN_OAUTH_CLIENT_ID,
    client_secret=Config.LINKEDIN_OAUTH_CLIENT_SECRET,
    redirect_url="/linkedin_login"
)
github_bp = make_github_blueprint(
    client_id=Config.GITHUB_OAUTH_CLIENT_ID,
    client_secret=Config.GITHUB_OAUTH_CLIENT_SECRET,
    redirect_url="/github_login"
)
google_bp = make_google_blueprint(
    client_id=Config.GOOGLE_OAUTH_CLIENT_ID,
    client_secret=Config.GOOGLE_OAUTH_CLIENT_SECRET,
    redirect_url="/google_login",
    scope=["profile", "email"]
)
facebook_bp = make_facebook_blueprint(
    client_id=Config.FACEBOOK_OAUTH_CLIENT_ID,
    client_secret=Config.FACEBOOK_OAUTH_CLIENT_SECRET,
    redirect_url="/facebook_login",
    scope=["email"]
)

app.register_blueprint(linkedin_bp, url_prefix="/login")
app.register_blueprint(github_bp, url_prefix="/login")
app.register_blueprint(google_bp, url_prefix="/login")
app.register_blueprint(facebook_bp, url_prefix="/login")

def get_or_create_user(email, name=None):
    user = User.query.filter_by(email=email).first()
    if not user:
        user = User(
            email=email,
            name=name or email.split("@")[0],
            password_hash=generate_password_hash(random_password()),
            created_at=datetime.utcnow()
        )
        db.session.add(user)
        try:
            db.session.commit()
        except IntegrityError:
            db.session.rollback()
            return None
    return user

@app.route("/linkedin_login")
def linkedin_login():
    if not linkedin.authorized:
        return redirect(url_for("linkedin.login"))
    resp = linkedin.get("/v2/emailAddress?q=members&projection=(elements*(handle~))")
    email = resp.json()["elements"][0]["handle~"]["emailAddress"]
    profile = linkedin.get("/v2/me")
    name = profile.json().get("localizedFirstName", "") + " " + profile.json().get("localizedLastName", "")
    user = get_or_create_user(email, name)
    if user:
        login_user(user)
        token = create_access_token(identity=user.id)
        return jsonify({"token": token})
    return jsonify({"error": "Login failed"}), 400

@app.route("/github_login")
def github_login():
    if not github.authorized:
        return redirect(url_for("github.login"))
    resp = github.get("/user")
    email = resp.json().get("email")
    name = resp.json().get("name")
    if not email:
        # Try to get emails
        emails_resp = github.get("/user/emails")
        for e in emails_resp.json():
            if e.get("primary"):
                email = e.get("email")
                break
    user = get_or_create_user(email, name)
    if user:
        login_user(user)
        token = create_access_token(identity=user.id)
        return jsonify({"token": token})
    return jsonify({"error": "Login failed"}), 400

@app.route("/google_login")
def google_login():
    if not google.authorized:
        return redirect(url_for("google.login"))
    resp = google.get("/oauth2/v2/userinfo")
    email = resp.json().get("email")
    name = resp.json().get("name")
    user = get_or_create_user(email, name)
    if user:
        login_user(user)
        token = create_access_token(identity=user.id)
        return jsonify({"token": token})
    return jsonify({"error": "Login failed"}), 400

@app.route("/facebook_login")
def facebook_login():
    if not facebook.authorized:
        return redirect(url_for("facebook.login"))
    resp = facebook.get("/me?fields=id,name,email")
    email = resp.json().get("email")
    name = resp.json().get("name")
    user = get_or_create_user(email, name)
    if user:
        login_user(user)
        token = create_access_token(identity=user.id)
        return jsonify({"token": token})
    return jsonify({"error": "Login failed"}), 400