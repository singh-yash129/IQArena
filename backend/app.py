import os
from dotenv import load_dotenv
from flask import Flask, send_from_directory, render_template, jsonify
from flask_jwt_extended import JWTManager 
from celery import Celery


load_dotenv()


from backend.extensions import db, migrate, csrf, mail, jwt, redis_client
from flask_wtf.csrf import generate_csrf
from backend.routes import admin_routes, user_routes, quiz_routes

app = Flask(__name__,
            static_folder="../frontend/dist",
            template_folder="../frontend/dist")

# --- Configuration ---
app.config.from_object('backend.config.Config')

app.config['UPLOAD_FOLDER'] = os.path.join(os.path.abspath(os.path.dirname(__file__)), 'uploads')


db.init_app(app)
migrate.init_app(app, db)
csrf.init_app(app)
mail.init_app(app)
jwt = JWTManager(app) 
# cache.init_app(app)



@jwt.token_in_blocklist_loader
def check_if_token_is_revoked(jwt_header, jwt_payload):

    jti = jwt_payload["jti"]
    
    token_in_redis = redis_client.get(f"jti:{jti}")
    
 
    return token_in_redis is not None
# --- Celery Setup ---
from celery.schedules import crontab

from datetime import timedelta
def make_celery(app):
    """Factory to create and configure a Celery instance."""
    celery = Celery(
        app.import_name,
        
        broker=app.config['CELERY_BROKER_URL'],
        backend=app.config.get('result_backend')
    )
    celery.conf.update(app.config)
    celery.conf.imports = ('backend.tasks.celery_tasks',)
    celery.conf.timezone = 'Asia/Kolkata'
    celery.conf.enable_utc = False  

    celery.conf.beat_schedule = { 
        'send-daily-reminders-every-minute': {
            'task': 'backend.tasks.celery_tasks.send_daily_reminders',
            'schedule': timedelta(minutes=1), 
            'args': (),
        },
        'generate-and-send-monthly-report-monthly': {
            'task': 'backend.tasks.celery_tasks.generate_and_send_monthly_report',
            'schedule': crontab(day_of_month=1, hour=22, minute=55), # 10 minutes past 9 PM on 2nd of every month
            'args': (),
        },
        'update-user-activity-daily': {
            'task': 'backend.tasks.celery_tasks.process_user_records_task',
            'schedule': timedelta(minutes=1), 
            'args': (),
        },
        'check-last-active-every-minute': {
            'task': 'backend.tasks.celery_tasks.last_active',
            'schedule': crontab(hour=13, minute=36),  # Check every day
            'args': (),
        },
        'publish-quiz-later': {
            'task': 'backend.tasks.celery_tasks.publish_later',
            'schedule': crontab(hour=14, minute=30),  # Check every day
            'args': (),
        },

    }


    return celery

celery = make_celery(app)

# --- Register Blueprints ---
app.register_blueprint(user_routes.bp)
app.register_blueprint(admin_routes.bp)
app.register_blueprint(quiz_routes.bp)

# --- Create Database Tables ---
with app.app_context():
    db.create_all()
    from backend.models.models import Admin
  

    username = os.getenv("ADMIN_USERNAME")
    password = os.getenv("ADMIN_PASSWORD")

    if not username or not password:
        raise RuntimeError("ADMIN_USERNAME and ADMIN_PASSWORD must be set in .env")

    if not Admin.query.filter_by(admin_id=username).first():
        admin = Admin(admin_id=username)
        admin.set_admin_password(password)
        
        db.session.add(admin)
        db.session.commit()
        print("✅ Default admin created.")


@app.route("/csrf-token", methods=["GET"])
def get_csrf_token():
    """Endpoint to provide a CSRF token to the frontend."""
    token = generate_csrf()

    return jsonify({"csrf_token": token})

@app.route('/uploads/<path:filename>', methods=['GET'])
def serve_upload(filename):
    """Serves files from the UPLOAD_FOLDER."""
    return send_from_directory(app.config['UPLOAD_FOLDER'], filename)


@app.route('/', defaults={'path': ''})
@app.route('/<path:path>')
def serve_vue(path):
    """
    Serves the Vue frontend. Handles client-side routing.
    """
    if path != "" and os.path.exists(os.path.join(app.static_folder, path)):
        return send_from_directory(app.static_folder, path)
    else:
        return send_from_directory(app.template_folder, 'index.html')


if __name__ == "__main__":
    app.run(debug=True, host='0.0.0.0', port=5000)