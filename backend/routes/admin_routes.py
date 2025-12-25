from flask import Blueprint, request, jsonify,make_response,url_for
from backend.models.models import Record, User, Subject, Chapter, Quiz, Question, Order, Transaction, Notification, UserActivity, BasicProfile, Communications, Education, SocialEngagement, BasicSettings, Privacy, Points, Badges
from backend.extensions import db
from datetime import datetime, timedelta
import uuid
from backend.utlis import save_base64_image
from sqlalchemy import func

from flask_jwt_extended import jwt_required, get_jwt_identity,create_access_token,create_refresh_token
from datetime import timedelta

bp = Blueprint("admin_routes", __name__, url_prefix="/admin")




@bp.route('/subjects/<string:subject_id>', methods=['GET'])
def get_subject_details(subject_id):
    subject = Subject.query.filter_by(subject_id=subject_id).first()

    if not subject:
        return jsonify({'error': 'Subject not found'}), 404

    chapters_data = []
    if hasattr(subject, 'chapters') and subject.chapters:
        for chapter in subject.chapters:
            quiz_count = Quiz.query.filter_by(chapter_id=getattr(chapter, 'chapter_id', None)).count()
            chapters_data.append({
                'id': getattr(chapter, 'chapter_id', ''),
                'name': getattr(chapter, 'chapter_name', ''),
                'description': getattr(chapter, 'chapter_description', ''),
                'subjectId': getattr(chapter, 'subject_id', ''),
                'totalQuizzes': quiz_count,
            })
    visitor_count = 0
    quizzes = Quiz.query.join(Chapter).filter(Chapter.subject_id == subject.subject_id).all()
    for quiz in quizzes:
        visitor_count += len(quiz.visited) if quiz.visited else 0
     


    subject_data = {
        'id': subject.subject_id,
        'name': subject.subject_name,
        'description': subject.subject_description,
        'image': subject.subject_image,
        'level': subject.subject_level,
    }
    response = {
        'subject': subject_data,
        'chapters': chapters_data,
        'visitor_count': visitor_count,  
        'user_count': User.query.count() 
    }

    return jsonify(response), 200



@bp.route('/users/<string:user_id>', methods=['GET'])
@jwt_required()
def get_user_data(user_id):

    user = User.query.filter_by(username=user_id).first()
    if not user:
        return jsonify({"msg": "User not found"}), 404

    # --- Fetching Data ---
    basic_profile = BasicProfile.query.filter_by(user_id=user_id).first()
    communications = Communications.query.filter_by(user_id=user_id).first()
    education = Education.query.filter_by(user_id=user_id).first()
    social_engagement = SocialEngagement.query.filter_by(user_id=user_id).first()
    basic_settings = BasicSettings.query.filter_by(user_id=user_id).first()
    user_activity = UserActivity.query.filter_by(user_id=user_id).first()
    privacy = Privacy.query.filter_by(user_id=user_id).first()
    points = Points.query.filter_by(user_id=user_id).first()
    badges = Badges.query.filter_by(user_id=user_id).all()

    # --- Quiz Stats Calculation ---
    records = Record.query.filter_by(user_id=user_id).all()
    total_score = 0
    total_questions = 0
    highest_score = 0
    quiz_names = []
    quizzes_visited = set()  # Using a set to avoid duplicates
    

    for rec in records:
        quiz = Quiz.query.filter_by(quiz_id=rec.quiz_id).first()
        if quiz:
            quiz_names.append(quiz.quiz_name)
       
            if quiz.visited:
                for entry in quiz.visited:     
                    if user.username in entry:
                        quizzes_visited.add(quiz.quiz_id)
                        break

        for attempt in rec.record or []:
            summary = attempt.get('summary', {})
            current_score = summary.get('total_score', 0)
            total_score += current_score
            total_questions += summary.get('total_questions', 0)
            if current_score > highest_score:
                highest_score = current_score

    quiz_attempted = 0
    for rec in records:
        if rec.record:
            quiz_attempted += len(rec.record)
    average_score = total_score / quiz_attempted if quiz_attempted > 0 else 0
    

    all_users = User.query.all()
    all_user_scores = []
    for u in all_users:
        user_records = Record.query.filter_by(user_id=u.username).all()
        user_total_score = sum(
            attempt.get('summary', {}).get('total_score', 0)
            for rec in user_records
            for attempt in (rec.record or [])
        )
        all_user_scores.append({'username': u.username, 'score': user_total_score})

    all_user_scores.sort(key=lambda x: x['score'], reverse=True)
    rank = next((i + 1 for i, item in enumerate(all_user_scores) if item['username'] == user_id), None)
    
    level = get_level_from_questions(total_questions)

    # --- Building the Final Response Dictionary ---
    user_data = {
        "username": user.username,
        "email_id": user.email_id,
        "subscription": user.subscription,
        "account_creation_date": user.account_creation_date,
        "provider": user.provider,
        "login_date": user.login_date,
        "quiz_names": list(set(quiz_names)),
        "rank": rank,
        "highest_score": highest_score,
        "average_score": round(average_score, 2), # Round to 2 decimal places
        "quiz_visited": len(quizzes_visited),
        "quiz_attempted": quiz_attempted,
        "basic_profile": {
            "first_name": basic_profile.first_name if basic_profile else None,
            "last_name": basic_profile.last_name if basic_profile else None,
            "date_of_birth": basic_profile.date_of_birth if basic_profile else None,
            "gender": basic_profile.gender if basic_profile else None,
            "profile_picture": basic_profile.profile_picture if basic_profile else None,
        } if basic_profile else None,
        "communications": {
            "primary_phone_number": communications.primary_phone_number if communications else None,
            "primary_email_id": communications.primary_email_id if communications else None,
            "secondary_phone_number": communications.secondary_phone_number if communications else None,
            "secondary_email_id": communications.secondary_email_id if communications else None,
        } if communications else None,
        "education": {
            "education_level": education.education_level if education else None,
            "education_stream": education.education_stream if education else None,
            "education_institute": education.education_institute if education else None,
            "education_start_date": education.education_start_date if education else None,
            "education_end_date": education.education_end_date if education else None,
            "education_percentage": education.education_percentage if education else None,
        } if education else None,
        "social_engagement": {
            "social_media_link": social_engagement.social_media_link if social_engagement else None,
        } if social_engagement else None,
        "basic_settings": {
            "default_screen_mode": basic_settings.default_screen_mode if basic_settings else None,
            "deactivation_request": basic_settings.deactivation_request if basic_settings else None,
            "deletion_request": basic_settings.deletion_request if basic_settings else None,
        } if basic_settings else None,
        "user_activity": {
            "daily_reminder": user_activity.daily_reminder == '1' if user_activity else None,
            "daily_reminder_time": user_activity.daily_reminder_time if user_activity else None,
            "monthly_activity_report": user_activity.monthly_activity_report == '1' if user_activity else None,
        } if user_activity else None,
        "privacy": {
            "profile_visibility": privacy.profile_visibility == '1' if privacy else None,
            "two_factor_authentication": privacy.two_factor_authentication == '1' if privacy else None,
            "two_factor_authentication_method": privacy.two_factor_authentication_method if privacy else None,
        } if privacy else None,
        "badges": [
            {"badge_name": b.badge_name, "badge_description": b.badge_description} for b in badges
        ] if badges else [],
        "points": {
            "total_points": points.total_points if points else None,
        } if points else None,
        "level": {
            "level_name": level,
            "level_description": "Solve Questions to boost up your level" # Add a relevant description here
        }
    }
    
    return jsonify(user_data)


@bp.route('/chapters/<string:chapter_id>', methods=['GET'])
def get_chapter_details(chapter_id):
    chapter = Chapter.query.filter_by(chapter_id=chapter_id).first()

    if not chapter:
        return jsonify({'error': 'Chapter not found'}), 404

    quizzes = Quiz.query.filter_by(chapter_id=chapter_id).all()
    chapter_data = {
        'id': chapter.chapter_id,
        'name': chapter.chapter_name,
        'description': chapter.chapter_description,
        'subjectId': chapter.subject_id,
        'image': chapter.subject.subject_image if chapter.subject else None,

    }
    quizzes_data = []
   

    for quiz in quizzes:
        quizzes_data.append({
            'id': quiz.quiz_id,
            'name': quiz.quiz_name,
            'description': quiz.quiz_description,
            'timing': quiz.timing,
            'premium': quiz.premium,
            'price': quiz.price,
            'status': quiz.status,
            'totalQuestions': len(quiz.questions) if quiz.questions else 0,  # Assuming relationship exists
            'chapterId': quiz.chapter_id,
        })

    visitor_count = 0
    if hasattr(quiz, 'visited'):
        for quiz in quizzes:
            visitor_count += len(quiz.visited) if quiz.visited else 0
    user_count = User.query.count()          

    return jsonify({'chapter': chapter_data, 'quizzes': quizzes_data, 'visitor_count': visitor_count, 'user_count': user_count}), 200


@bp.route('/quizzes/<string:quiz_id>', methods=['GET'])
@jwt_required()
def get_quiz_details(quiz_id):
    # Ensure the user is an admin
    current_user_identity = get_jwt_identity()
    if current_user_identity != 'admin':
        return jsonify({'error': 'Unauthorized access'}), 403

    quiz = Quiz.query.filter_by(quiz_id=quiz_id).first()
    if not quiz:
        return jsonify({'error': 'Quiz not found'}), 404

    # Build quiz info for frontend
    chapter = Chapter.query.filter_by(chapter_id=quiz.chapter_id).first()
    subject = Subject.query.filter_by(subject_id=chapter.subject_id).first() if chapter else None

    quiz_data = {
        "id": quiz.quiz_id,
        "name": quiz.quiz_name,
        "timing": quiz.timing,
        "chapterId": quiz.chapter_id,
        "subjectId": subject.subject_id if subject else "",
        "premium": quiz.premium,
        "price": quiz.price,
        "status": quiz.status,
        "description": quiz.quiz_description,
        "totalQuestions": len(quiz.questions) if quiz.questions else 0,
        "visitorCount": len(quiz.visited) if quiz.visited else 0,
        "createdAt": quiz.date.strftime("%Y-%m-%d %H:%M:%S") if quiz.date else "",
        "image": subject.subject_image if subject else "",
        "questions": []
    }

    # Build questions list
    for question in quiz.questions:
        options = [question.option_A, question.option_B, question.option_C, question.option_D]
        # Remove None or empty options
        options = [opt for opt in options if opt is not None and opt != ""]
        quiz_data["questions"].append({
            "id": question.question_id,
            "text": question.question_text,
            "options": options,
            "correctOption": question.correct_options,
            "correctAnswer": question.correct_answer,
            "type": question.question_type,
            "difficulty": question.question_level,
        })

    return jsonify({"Quiz": quiz_data}), 200
from backend.models.models import Admin
@bp.route('/login', methods=['POST'])
def login_admin():
    data = request.get_json()

    if not data or not data.get('username') or not data.get('password'):
        return jsonify({'success': False, 'message': 'Username and password required'}), 400

    admin = Admin.query.first()

    if admin and data.get('username') == admin.admin_id and admin.check_admin_password(data.get('password')):
        admin_token = create_access_token(
            identity='admin',
            expires_delta=timedelta(days=1),
            additional_claims={"role": "admin"}
        )

        # Create a welcome notification
        noti = Notification(
            user_id='admin',
            message="✨ Welcome Admin Sir! You have successfully logged in. Let's start managing the quizzes!"
        )
        db.session.add(noti)
        db.session.commit()

        return make_response(jsonify({
            'success': True,
            'message': 'Login successful',
            'admin_token': admin_token,
            'type': 'admin'
        }), 200)

    return jsonify({'success': False, 'message': 'Invalid credentials'}), 401





def asdict(model):
    return {c.name: getattr(model, c.name) for c in model.__table__.columns}

@bp.route('/notifications', methods=['GET'])
@jwt_required()
def get_admin_notifications():
    user = get_jwt_identity()
    notifications = Notification.query.filter_by(user_id=user).all()
    noti = [{
        'id': n.id,
        'message': n.message,
    } for n in notifications]
    noti.reverse()
    return jsonify(noti), 200


@bp.route('/notification/read', methods=['POST'])
@jwt_required()
def mark_admin_notifications_read():
    user = get_jwt_identity()
    data = request.get_json()
    notification_ids = data.get("id")
    if not notification_ids:
        return jsonify({"message": "No notification IDs provided"}), 400
    notifica = Notification.query.filter_by(user_id=user, id=notification_ids).first()
    if notifica:
        db.session.delete(notifica)
        db.session.commit()
        return jsonify({"message": "Notification marked as read"}), 200
       
    return jsonify({"message": "Notification not found"}), 404

@bp.route('/Dashboard', methods=['GET'])
@jwt_required()  # Ensure access token is used
def adminDashboard():
    admin_user = get_jwt_identity()
    if admin_user != 'admin':
        return jsonify({'error': 'Unauthorized access'}), 403
    
    # Get total counts
    total_users = User.query.count()
    total_quizzes = Quiz.query.count()
    total_orders = Order.query.count()
    total_revenue = db.session.query(func.sum(Transaction.amount)).scalar() or 0

    # Get increments (last 7 days compared to previous 7 days)
    seven_days_ago = datetime.utcnow() - timedelta(days=7)
    fourteen_days_ago = datetime.utcnow() - timedelta(days=14)

    users_last_week = User.query.filter(User.account_creation_date >= seven_days_ago).count()
    users_prev_week = User.query.filter(User.account_creation_date.between(fourteen_days_ago, seven_days_ago)).count()
    user_incre = users_last_week - users_prev_week

    quizzes_last_week = Quiz.query.filter(Quiz.date >= seven_days_ago).count()
    quizzes_prev_week = Quiz.query.filter(Quiz.date.between(fourteen_days_ago, seven_days_ago)).count()
    quiz_incre = quizzes_last_week - quizzes_prev_week

    orders_last_week = Order.query.filter(Order.timestamp >= seven_days_ago).count()
    orders_prev_week = Order.query.filter(Order.timestamp.between(fourteen_days_ago, seven_days_ago)).count()
    order_incre = orders_last_week - orders_prev_week

    revenue_last_week = db.session.query(func.sum(Transaction.amount)).filter(Transaction.timestamp >= seven_days_ago).scalar() or 0
    revenue_prev_week = db.session.query(func.sum(Transaction.amount)).filter(Transaction.timestamp.between(fourteen_days_ago, seven_days_ago)).scalar() or 0
    revenue_incre = revenue_last_week - revenue_prev_week

    # Transaction data for the table
    transactions = Transaction.query.all()
    transaction_data = [
        {
            "transaction_id": t.transaction_id,
            "username": t.order.user.username,  # Assuming relationship is correctly set up in models
            "payment_mode": t.payment_mode,
            "order_id": t.order_id,
            "payment_amount": t.amount,
            "status": t.status
        } for t in transactions
    ]

    # Monthly order data for chart
    orders_per_month = db.session.query(
        func.extract('month', Order.timestamp).label('month'),
        func.count(Order.order_id)
    ).group_by('month').order_by('month').all()
    order_chart_data = {int(month): count for month, count in orders_per_month}

    # Monthly revenue data for chart
    revenue_per_month = db.session.query(
        func.extract('month', Transaction.timestamp).label('month'),
        func.sum(Transaction.amount)
    ).group_by('month').order_by('month').all()
    revenue_chart_data = {int(month): float(amount) for month, amount in revenue_per_month if amount is not None}

    return jsonify({
        'admin_user': admin_user,
        'total_user': total_users,
        'total_quiz': total_quizzes,
        'total_order': total_orders,
        'total_revenue': total_revenue,
        'user_incre': user_incre,
        'quiz_incre': quiz_incre,
        'order_incre': order_incre,
        'revenue_incre': revenue_incre,
        'transaction_data': transaction_data,
        'order_chart_data': order_chart_data,
        'revenue_chart_data': revenue_chart_data
    })



from flask import jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from datetime import datetime, timedelta
from sqlalchemy import func, desc
from backend.models.models import  Quiz, Question, Score, User
 # assuming Blueprint is named 'bp'

@bp.route('/quizAnalytics/fullData', methods=['GET'])
@jwt_required()
def quiz_analytics_full_data():
    admin_user = get_jwt_identity()
    if admin_user != 'admin':
        return jsonify({'error': 'Unauthorized access'}), 403

    from datetime import timezone
    now = datetime.now(timezone.utc)
    seven_days_ago = now - timedelta(days=7)
    fourteen_days_ago = now - timedelta(days=14)

    # Total quizzes
    total_quizzes = Quiz.query.count()

    # Active quizzes (status == 'Active')
    active_quizzes = Quiz.query.filter(Quiz.status == 'Active').count()

    # Upcoming quizzes (date in future)
    upcoming_quizzes = Quiz.query.filter(Quiz.status == 'Inactive').count()

    # Total questions
    total_questions = Question.query.count()

    # Percentage change calculations (example logic; can be improved)
    prev_total = Quiz.query.filter(Quiz.date.between(fourteen_days_ago, seven_days_ago)).count()
    prev_active = Quiz.query.filter(Quiz.status == 'Active', Quiz.date.between(fourteen_days_ago, seven_days_ago)).count()
    prev_upcoming = Quiz.query.filter(Quiz.date > fourteen_days_ago, Quiz.date <= seven_days_ago).count()
    prev_questions = Question.query.join(Quiz).filter(Quiz.date.between(fourteen_days_ago, seven_days_ago)).count()

    def calc_change(current, prev):
        if prev == 0:
            return float(current) * 100 if current else 0.0
        return round(((current - prev) / prev) * 100, 1)

    totalChange = calc_change(total_quizzes, prev_total)
    activeChange = calc_change(active_quizzes, prev_active)
    upcomingChange = calc_change(upcoming_quizzes, prev_upcoming)
    questionChange = calc_change(total_questions, prev_questions)

    # Quiz Table
    quiz_table = [{
        "id": quiz.quiz_id,
        "name": quiz.quiz_name,
        "numQuestions": len(quiz.questions),
        "visited": len(quiz.visited), 
        "notVisited": User.query.filter(User.username.notin_(quiz.visited)).count(), 
        "time": f"{quiz.timing} mins",
        "date": quiz.date.strftime("%Y-%m-%d"),
        "status": quiz.status,
        "premium": quiz.premium,
    } for quiz in Quiz.query.all()]

    # Quiz User Table (score-based analytics per quiz)
    quiz_user_table = []
    all_quizzes = Quiz.query.all()
    for quiz in all_quizzes:
        # Initialize stats
        highest_score = 0
        avg_score = 0
        last_active = None
        topper = None
        till_attempted = 0
        topper_user = ''
        scores = []
        # Get all records for this quiz
        records = Record.query.filter_by(quiz_id=quiz.quiz_id).all()
        for rec in records:
          
            for idx, data in enumerate(rec.record):
                summary = data.get("summary", {})
                if not summary:
                    from datetime import timezone
                    summary = {
                        "correct": data.get("correct", 0),
                        "incorrect": data.get("incorrect", 0),
                        "skipped": data.get("skipped", 0),
                        "total_questions": data.get("total_questions", 0),
                        "total_time_taken": data.get("total_time_taken", 0),
                        "total_score": data.get("total_score", 0),
                        "max_score": data.get("max_score", 0),
                        "Date": data.get("Date", rec.timestamp.isoformat() if hasattr(rec, "timestamp") else datetime.now(timezone.utc).isoformat()),
                    }
                username = rec.user.username if hasattr(rec, "user") and rec.user else f"user_{idx}"
                score = summary.get("total_score", 0)
                scores.append((score, username, summary.get("Date")))
                till_attempted += 1
            till_attempted += 1

        if scores:
            # Highest score and topper
            highest_score, topper_username, last_active = max(scores, key=lambda x: x[0])
            avg_score = round(sum(s[0] for s in scores) / len(scores), 2)
            # Last active: most recent Date
            last_active = max(s[2] for s in scores)
            if topper_user and hasattr(topper_user, "basic_profile") and topper_user.basic_profile:
                topper = f"{topper_user.basic_profile.first_name or ''} {topper_user.basic_profile.last_name or ''}".strip()
                if not topper:
                    topper = topper_username
            else:
                topper = topper_username
        else:
            highest_score = 0
            avg_score = 0
            topper = None
            last_active = None
            topper = None
            last_active = None

        quiz_user_table.append({
            "id": quiz.quiz_id,
            "name": quiz.quiz_name,
            "highestScore": highest_score,
            "avgScore": avg_score,
            "lastActive": last_active,
            "topper": topper,
            "tillAttempted": till_attempted,
            "status": quiz.status,
            "premium": quiz.premium,
        })
    attempted_quizzes = 0
    fo= Record.query.all()
    for record in fo:
        if record.record:
            attempted_quizzes += len(record.record)
    attempt_list=[]
    for record in fo:
        attempt_list.append(record.quiz_id)        
    return jsonify({
        "inf": {
            "total": total_quizzes,
            "active": active_quizzes,
            "upcoming": upcoming_quizzes,
            "question": total_questions,
            "totalChange": totalChange,
            "activeChange": activeChange,
            "upcomingChange": upcomingChange,
            "questionChange": questionChange
        },
        "quizTable": quiz_table,
        "quizUserTable": quiz_user_table,
        "attempted": attempted_quizzes,
        "attemptList": attempt_list
    })












from flask_jwt_extended import get_jwt_identity, jwt_required
from backend.extensions import redis_client
from flask_jwt_extended import get_jwt
from datetime import timedelta

@bp.route("/logout", methods=["POST"])
@jwt_required()
def logout():
    current_user_identity = get_jwt_identity()
  
 
    jti = get_jwt()["jti"]
    

    redis_client.setex(f"jti:{jti}", timedelta(hours=1), "revoked")
    
    return jsonify({"message": "Logout successful."}), 200


@bp.route('/Dashboard/generateQuiz', methods=['GET', 'POST'])
@jwt_required()
def handle_quiz():
    # Ensure the user is an admin
    current_user_identity = get_jwt_identity()
    if current_user_identity != 'admin':
        return jsonify({'error': 'Unauthorized access'}), 403
    if request.method == 'GET':
        subjects = Subject.query.all()
        if not subjects:
            return jsonify({'success': True, 'message': 'No subject available'}), 200

        return jsonify({'subjects': [{
            "subject_id": sub.subject_id,
            "subject_name": sub.subject_name,
            "subject_description": sub.subject_description,
            "subject_image": sub.subject_image,  # This will return the saved image filename
            "subject_level": sub.subject_level
        } for sub in subjects]}), 200

    elif request.method == 'POST':
        data = request.get_json()
        if not data or 'subject_name' not in data or 'subject_level' not in data:
            return jsonify({"error": "Invalid data"}), 400

        # Handle Base64 image
        base64_image = data.get('subject_image', None)
        subject_image_filename = None  

        if base64_image:
            subject_image_filename, error = save_base64_image(base64_image)
            if error:
                return jsonify({"error": error}), 400  # Return error if image saving fails

        # Create new subject entry
        new_subject = Subject(
            subject_id=str(uuid.uuid4()),
            subject_name=data['subject_name'],
            subject_description=data.get('subject_description', ''),
            subject_image=subject_image_filename,  
            subject_level=data['subject_level']
        )
        noti = Notification(
            user_id='admin',
            message=f"📚Hurrah! New Subject Generated: {data['subject_name']} (Level: {data['subject_level']})"
        )
        db.session.add(noti)

        db.session.add(new_subject)
        db.session.commit()

        return jsonify({"message": "Quiz generated successfully", "image": subject_image_filename}), 201
    

@bp.route('/Dashboard/generateQuiz/<string:subject_id>', methods=['PUT','DELETE'])
@jwt_required()
def edit_subject(subject_id):
    # Ensure the user is an admin
    current_user_identity = get_jwt_identity()  
    if current_user_identity != 'admin':
        return jsonify({'error': 'Unauthorized access'}), 403

    subject = Subject.query.get(subject_id)
    if request.method == 'PUT':
        
        data = request.json
        subject.subject_name = data.get("subject_name", subject.subject_name)
        subject.subject_level = data.get("subject_level", subject.subject_level)
        subject.subject_description = data.get("subject_description", subject.subject_description)
        subject.subject_image = data.get("subject_image", subject.subject_image)
        noti = Notification(
            user_id='admin',
            message=f"📚Hurrah! Subject Updated: {subject.subject_name} (Level: {subject.subject_level})",
        )
        db.session.add(noti)
        db.session.commit()
        return jsonify({"message": "Subject updated successfully"})
    elif request.method =='DELETE':
        noti = Notification(
            user_id='admin',
            message=f"📚 Oops! Subject Deleted: {subject.subject_name} (Level: {subject.subject_level})",
        )
        db.session.add(noti)
        db.session.delete(subject)
        db.session.commit()
        return jsonify({"message": "Subject deleted successfully"})

# Delete Subject



@bp.route('/Dashboard/<string:id>/chapterSetup', methods=['GET'])
@jwt_required()
def get_chapters(id):
    # Ensure the user is an admin
    current_user_identity = get_jwt_identity()
    if current_user_identity != 'admin':
        return jsonify({'error': 'Unauthorized access'}), 403
    
    subject = Subject.query.filter_by(subject_id=id).first()
    print(id,subject)
    if not subject:
        return jsonify({"error": "Subject not found"}), 404
    
    chapters = Chapter.query.filter_by(subject_id=id).all()
    chapters_list = [
        {
            "chapter_id": ch.chapter_id,
            "chapter_name": ch.chapter_name,
            "description": ch.chapter_description,
            "subject_id": ch.subject_id,
            "quiz_count": Quiz.query.filter_by(chapter_id=ch.chapter_id).count() 
        }
        for ch in chapters
    ]

    return jsonify({
        "subject": {
            "subject_id": subject.subject_id,
            "subject_name": subject.subject_name,
            "subject_description": subject.subject_description,
            "subject_image": subject.subject_image,
            "subject_level": subject.subject_level
        },
        "chapters": chapters_list
    }), 200

# 📌 Create a New Chapter
@bp.route('/chapters', methods=['POST'])
@jwt_required()
def add_chapter():
    # Ensure the user is an admin
    current_user_identity = get_jwt_identity()
    if current_user_identity != 'admin':
        return jsonify({'error': 'Unauthorized access'}), 403
    data = request.get_json()
    if not data.get("chapter_name") or not data.get("subject_id"):
        return jsonify({"error": "Missing required fields"}), 400

    new_chapter = Chapter(
        chapter_id=str(uuid.uuid4()),
        chapter_name=data["chapter_name"],
        chapter_description=data.get("description", ""),
        subject_id=data["subject_id"]
    )
    sub= Subject.query.get(data["subject_id"])

    noti = Notification(
        user_id='admin',
        message=f"📚Hurrah! New Chapter Added: {new_chapter.chapter_name} (Subject: {sub.subject_name})",
    )
    db.session.add(noti)
    db.session.add(new_chapter)
    db.session.commit()

    return jsonify({"message": "Chapter added successfully", "chapter_id": new_chapter.chapter_id}), 201


@bp.route('/chapters/<string:chapter_id>', methods=['PUT','DELETE'])
@jwt_required()
def update_chapter(chapter_id):
    # Ensure the user is an admin
    current_user_identity = get_jwt_identity()
    if current_user_identity != 'admin':
        return jsonify({'error': 'Unauthorized access'}), 403
    if request.method =='PUT':
        chapter = Chapter.query.get(chapter_id)
        print(chapter)
        if not chapter:
            return jsonify({"error": "Chapter not found"}), 404

        data = request.get_json()
        chapter.chapter_name = data.get("chapter_name", chapter.chapter_name)
        chapter.chapter_description = data.get("description", chapter.chapter_description)
        sub = Subject.query.get(chapter.subject_id)
        noti = Notification(
            user_id='admin',
            message=f"📚 Wow! Chapter updated: {chapter.chapter_name} (Subject: {sub.subject_name})",
        )
        db.session.add(noti)
        db.session.commit()
        return jsonify({"message": "Chapter updated successfully"}), 200
    elif request.method == "DELETE":
        chapter = Chapter.query.get(chapter_id)
        if not chapter:
            return jsonify({"error": "Chapter not found"}), 404

        sub = Subject.query.get(chapter.subject_id)
        noti = Notification(
            user_id='admin',
            message=f"📚 Oops! Chapter deleted: {chapter.chapter_name} (Subject: {sub.subject_name})",
        )
        db.session.add(noti)
        db.session.delete(chapter)
        db.session.commit()
        return jsonify({"message": "Chapter deleted successfully"}), 200
            
        
        





@bp.route('/Dashboard/<string:subject_id>/<string:chapter_id>/Quiz', methods=['GET'])
@jwt_required()
def get_quizzes(subject_id, chapter_id):
    # Ensure the user is an admin
    current_user_identity = get_jwt_identity()
    if current_user_identity != 'admin':
        return jsonify({'error': 'Unauthorized access'}), 403
    chapter = Chapter.query.filter_by(chapter_id=chapter_id, subject_id=subject_id).first()
    
    if not chapter:
        return jsonify({"error": "Chapter not found"}), 404
    
    quizzes = Quiz.query.filter_by(chapter_id=chapter_id).all()
    
    quiz_list = [
        {
            "quiz_id": quiz.quiz_id,
            "quiz_name": quiz.quiz_name,
            "description": quiz.quiz_description,
            "timing": quiz.timing,
            "total_questions": len(quiz.questions),
            "chapter_id": quiz.chapter_id,
            "premium": quiz.premium,
            "price": quiz.price,
            "duration": quiz.timing,
            "status": quiz.status,
            "publishDate": quiz.publish_date,
        }
        for quiz in quizzes
    ]
    
    return jsonify({
        "subject": {
            "subject_id": chapter.subject.subject_id,
            "subject_name": chapter.subject.subject_name,
            "subject_description": chapter.subject.subject_description,
            "subject_level": chapter.subject.subject_level
        },
        "chapter": {
            "chapter_id": chapter.chapter_id,
            "chapter_name": chapter.chapter_name,
            "chapter_description": chapter.chapter_description
        },
        "quizzes": quiz_list
    }), 200


@bp.route('/quizes', methods=['POST'])
@jwt_required()
def add_quiz():
    # Ensure the user is an admin
    current_user_identity = get_jwt_identity()
    if current_user_identity != 'admin':
        return jsonify({'error': 'Unauthorized access'}), 403
    data = request.get_json()
    
    if not data.get("quiz_name") or not data.get("chapter_id"):
        return jsonify({"error": "Missing required fields"}), 400

    new_quiz = Quiz(
        quiz_id=str(uuid.uuid4()),
        quiz_name=data["quiz_name"],
        quiz_description=data.get("description", ""),
        timing=data["duration"],
        premium=data.get("premium", "free"),
        status=data.get("status", "Inactive"),
        price=data['price'],
        chapter_id=data["chapter_id"]
    )
    chapter = Chapter.query.get(data["chapter_id"])
    subject = Subject.query.get(chapter.subject_id) if chapter else None

    noti = Notification(
        user_id='admin',
        message=f"📚 Hurrah! New Quiz Added: {new_quiz.quiz_name} (Chapter: {chapter.chapter_name}, Subject: {subject.subject_name})",
    )
    db.session.add(noti)

    db.session.add(new_quiz)
    db.session.commit()

    return jsonify({"message": "Quiz added successfully", "quiz_id": new_quiz.quiz_id}), 201

@bp.route('/quizes/<quiz_id>/publish', methods=['POST'])
@jwt_required()
def publish_quiz(quiz_id):
    # Ensure the user is an admin
    current_user_identity = get_jwt_identity()
    if current_user_identity != 'admin':
        return jsonify({'error': 'Unauthorized access'}), 403
    data = request.get_json()
    quiz = Quiz.query.get(quiz_id)
    if not quiz:
        return jsonify({"error": "Quiz not found"}), 404
    noti= Notification(
        user_id='admin',
        message=f"📚 Hurrah! Quiz Published: {quiz.quiz_name} (Chapter: {quiz.chapter.chapter_name}, Subject: {quiz.chapter.subject.subject_name})",
    )
    db.session.add(noti)
    quiz.status = "Active" if not data.get('publishDate') else "Inactive"  # Set status based on publishDate
    quiz.publish_date = data.get("publishDate")  # Set current time as publish date
    db.session.commit()
    
    return jsonify({"message": "Quiz published successfully"}), 200
@bp.route('/quizes/<quiz_id>/unpublish', methods=['POST'])
@jwt_required()
def unpublish_quiz(quiz_id):
    # Ensure the user is an admin
    current_user_identity = get_jwt_identity()
    if current_user_identity != 'admin':
        return jsonify({'error': 'Unauthorized access'}), 403
    
    quiz = Quiz.query.get(quiz_id)
    if not quiz:
        return jsonify({"error": "Quiz not found"}), 404
    noti= Notification(
        user_id='admin',
        message=f"📚 Oops! Quiz Unpublished: {quiz.quiz_name} (Chapter: {quiz.chapter.chapter_name}, Subject: {quiz.chapter.subject.subject_name})",
    )
    db.session.add(noti)
    quiz.status = "Inactive"
    quiz.publish_date = None  # Reset publish date if it was set
    db.session.commit()
    
    return jsonify({"message": "Quiz unpublished successfully"}), 200




@bp.route('/quizes/<string:quiz_id>', methods=['PUT', 'DELETE'])
@jwt_required()
def update_or_delete_quiz(quiz_id):
    # Ensure the user is an admin
    current_user_identity = get_jwt_identity()
    if current_user_identity != 'admin':
        return jsonify({'error': 'Unauthorized access'}), 403
    quiz = Quiz.query.get(quiz_id)
    
    if not quiz:
        return jsonify({"error": "Quiz not found"}), 404

    if request.method == 'PUT':
        data = request.get_json()
        quiz.quiz_name = data.get("quiz_name", quiz.quiz_name)
        quiz.quiz_description = data.get("description", quiz.quiz_description)
        quiz.timing = data.get("timing", quiz.timing)
        quiz.premium = data.get("premium", quiz.premium)
        quiz.status = data.get("status", quiz.status)
        quiz.price = data.get("price", quiz.price)
        noti= Notification(
            user_id='admin',
            message=f"📚 Wow! Quiz updated: {quiz.quiz_name} (Chapter: {quiz.chapter.chapter_name}, Subject: {quiz.chapter.subject.subject_name})",
        )
        db.session.add(noti)
        db.session.commit()
        return jsonify({"message": "Quiz updated successfully"}), 200

    elif request.method == "DELETE":
        noti= Notification(
            user_id='admin',
            message=f"📚 Oops! Quiz deleted: {quiz.quiz_name} (Chapter: {quiz.chapter.chapter_name}, Subject: {quiz.chapter.subject.subject_name})",
        )
        db.session.add(noti)
        db.session.delete(quiz)
        db.session.commit()
        return jsonify({"message": "Quiz deleted successfully"}), 200
    

@bp.route('/Dashboard/<quiz_id>/Question', methods=['GET']) 
@jwt_required()   
def get_question(quiz_id):
    # Ensure the user is an admin
    current_user_identity = get_jwt_identity()
    if current_user_identity != 'admin':
        return jsonify({'error': 'Unauthorized access'}), 403
    quiz = Quiz.query.filter_by(quiz_id=quiz_id).first()
    if not quiz:
        return jsonify({"error": "Quiz not found"}), 404
    
    chapter = Chapter.query.filter_by(chapter_id=quiz.chapter_id).first()
    subject = Subject.query.filter_by(subject_id=chapter.subject_id).first() if chapter else None
    questions = Question.query.filter_by(quiz_id=quiz_id).all()

    return jsonify({
        "quiz": {
            "quiz_id": quiz.quiz_id,
            "quiz_name": quiz.quiz_name,
            "total_question": len(questions),
            "quiz_description": quiz.quiz_description
        },
        "chapter": {
            "chapter_id": chapter.chapter_id,
            "chapter_name": chapter.chapter_name
        } if chapter else {},
        "subject": {
            "subject_id": subject.subject_id,
            "subject_name": subject.subject_name,
            "subject_level": subject.subject_level
        } if subject else {},
        "questions": [
            {
                "question_id": q.question_id,
                "description": q.question_text,
                "answer_type": q.question_type,
                "difficulty": q.question_level,
                "options": [q.option_A, q.option_B, q.option_C, q.option_D],
                "correct_answer": q.correct_answer,
                # Convert correct_options to a list (for checkbox type)
                "correct_options": q.correct_options.split(",") if q.question_type == "checkbox" else [q.correct_options],
            } for q in questions
        ]
    })


@bp.route('/Dashboard/<quiz_id>/Question', methods=['POST'])
@jwt_required()
def add_question(quiz_id):
    # Ensure the user is an admin
    current_user_identity = get_jwt_identity()
    if current_user_identity != 'admin':
        return jsonify({'error': 'Unauthorized access'}), 403
    data = request.get_json()
    
    answertype = data.get("answertype")

    # Determine correct answer
    correct_option = data.get("CorrectOption")

    # If answertype is checkbox, extract multiple correct options
    if answertype == "checkbox":
        correct_option_list = []
        if data.get("checkBoxA"): correct_option_list.append("OptionA")
        if data.get("checkBoxB"): correct_option_list.append("OptionB")
        if data.get("checkBoxC"): correct_option_list.append("OptionC")
        if data.get("checkBoxD"): correct_option_list.append("OptionD")

        correct_option = ", ".join(correct_option_list) 

    new_question = Question(
        question_id=str(uuid.uuid4()),
        question_text=data.get("QuestionDescription"),
        option_A=data.get("OptionA"),
        option_B=data.get("OptionB"),
        option_C=data.get("OptionC"),
        option_D=data.get("OptionD"),
        correct_answer=data.get("CorrectAnswer"),  
        correct_options=correct_option,  
        quiz_id=quiz_id,
        question_type=answertype,
        question_level=data.get("difficultylevel")
    )
    quiz = Quiz.query.filter_by(quiz_id=quiz_id).first()
    noti= Notification(
        user_id='admin',
        message=f"📚 New Question Added: {new_question.question_text} (Quiz: {quiz.quiz_name})",
    )
    db.session.add(noti)
    db.session.add(new_question)
    db.session.commit()
    return jsonify({"message": "Question added successfully"}), 201



@bp.route('/Dashboard/<quiz_id>/Question/<question_id>', methods=['PUT'])
@jwt_required()
def update_question(quiz_id, question_id):
    # Ensure the user is an admin
    current_user_identity = get_jwt_identity()
    question = Question.query.filter_by(quiz_id=quiz_id, question_id=question_id).first()
    if not question:
        return jsonify({"error": "Question not found"}), 404

    data = request.get_json()
    answertype = data.get("answertype", question.question_type) 


    correct_option = data.get("CorrectOption", question.correct_options)

    if answertype == "checkbox":
        correct_option_list = []
        if data.get("checkBoxA"): correct_option_list.append("OptionA")
        if data.get("checkBoxB"): correct_option_list.append("OptionB")
        if data.get("checkBoxC"): correct_option_list.append("OptionC")
        if data.get("checkBoxD"): correct_option_list.append("OptionD")

        correct_option = ", ".join(correct_option_list)  

    # Update question fields
    question.question_text = data.get("QuestionDescription", question.question_text)
    question.option_A = data.get("OptionA", question.option_A)
    question.option_B = data.get("OptionB", question.option_B)
    question.option_C = data.get("OptionC", question.option_C)
    question.option_D = data.get("OptionD", question.option_D)
    question.correct_answer = data.get("CorrectAnswer", question.correct_answer)
    question.correct_options = correct_option  # Correct option updated dynamically
    question.question_type = answertype
    question.question_level = data.get("difficultylevel", question.question_level)
    quiz = Quiz.query.filter_by(quiz_id=quiz_id).first()
    noti = Notification(
        user_id='admin',
        message=f"📚 Question Updated: {question.question_text} (Quiz: {quiz.quiz_name})  (Question_id: {question.question_id})",
    )
    db.session.add(noti)
    db.session.commit()
    return jsonify({"message": "Question updated successfully"}), 200


@bp.route('/Dashboard/<quiz_id>/Question/<question_id>', methods=['DELETE'])
@jwt_required()
def delete_question(quiz_id, question_id):
    # Ensure the user is an admin
    current_user_identity = get_jwt_identity()
    if current_user_identity != 'admin':
        return jsonify({'error': 'Unauthorized access'}), 403
    
    question = Question.query.filter_by(quiz_id=quiz_id, question_id=question_id).first()
    if not question:
        return jsonify({"error": "Question not found"}), 404
    quiz= Quiz.query.filter_by(quiz_id=quiz_id).first()
    noti = Notification(
        user_id='admin',
        message=f"📚 Question Deleted: {question.question_text} (Quiz: {quiz.quiz_name})  (Question_id: {question.question_id})",
    )
    db.session.add(noti)
    db.session.delete(question)
    db.session.commit()
    return jsonify({"message": "Question deleted successfully"}), 200



from backend.models.models import Badges, Level, BasicSettings, Score
from sqlalchemy import or_
from flask import jsonify
from sqlalchemy.orm import joinedload
from sqlalchemy import func
from backend.models.models import Help
from flask_jwt_extended import jwt_required
from backend.utlis import send_text_email
from sqlalchemy import desc
def get_level_from_questions(total_questions):
        levels = [
            (1, 10, "Level 1"),
            (11, 30, "Level 2"),
            (31, 50, "Level 3"),
            (51, 70, "Level 4"),
            (71, 90, "Level 5"),
            (91, 110, "Level 6"),
            (111, 130, "Solver"),
            (131, 300, "Pro"),
            (301, 500, "Expert"),
            (501, 1000, "Master"),
            (1001, 2000, "Legend"),
            (2001, 5000, "Ultra Legend"),
        ]
        for min_q, max_q, level in levels:
            if min_q <= total_questions <= max_q:
                return level
        return "Beginner"


@bp.route('/global-rank', methods=['GET'])
@jwt_required()
def global_rank_admin():
        # Aggregate total score, total questions, badges, etc. for all users
        users = User.query.all()
        user_stats = []
        for user in users:
            username = user.username
            records = Record.query.filter_by(user_id=username).all()
            total_score = 0
            total_questions = 0
            quiz_attempted = len(records)
            for rec in records:
                for attempt in rec.record or []:
                    summary = attempt.get('summary', {})
                    total_score += summary.get('total_score', 0)
                    total_questions += summary.get('total_questions', 0)
            badges = Badges.query.filter_by(user_id=username).count()
            level = get_level_from_questions(total_questions)
            user_stats.append({
                "username": username,
                "fullName": (user.basic_profile[0].first_name + ' ' + user.basic_profile[0].last_name if user.basic_profile else username),
                "avatar": (user.basic_profile[0].profile_picture if user.basic_profile else ""),
                "globalRank": total_score,
                "quizAttempted": quiz_attempted,
                "level": level,
                "badges": badges
            })
        # Sort by globalRank descending, assign rank
        user_stats.sort(key=lambda x: x["globalRank"], reverse=True)
        for idx, stat in enumerate(user_stats):
            stat["globalRank"] = idx + 1
        return jsonify(user_stats)
@bp.route('/quiz-rank', methods=['GET'])
@jwt_required()
def quiz_rank_admin():
        # For each quiz, aggregate user scores and ranks
        quizzes = Quiz.query.all()
        quiz_rankings = {}
        for quiz in quizzes:
            quiz_id = quiz.quiz_id
            records = Record.query.filter_by(quiz_id=quiz_id).all()
            user_scores = []
            for rec in records:
                user = User.query.filter_by(username=rec.user_id).first()
                total_score = 0
                total_questions = 0
                for attempt in rec.record or []:
                    summary = attempt.get('summary', {})
                    total_score += summary.get('total_score', 0)
                    total_questions += summary.get('total_questions', 0)
                badges = Badges.query.filter_by(user_id=rec.user_id).count()
                level = get_level_from_questions(total_questions)
                user_scores.append({
                    "username": rec.user_id,
                    "fullName": (user.basic_profile[0].first_name + ' ' + user.basic_profile[0].last_name if user and user.basic_profile else rec.user_id),
                    "avatar": (user.basic_profile[0].profile_picture if user and user.basic_profile else ""),
                    "quizRank": total_score,
                    "quizAttempted": len(records),
                    "level": level,
                    "badges": badges
                })
            # Sort by quizRank descending, assign rank
            user_scores.sort(key=lambda x: x["quizRank"], reverse=True)
            for idx, stat in enumerate(user_scores):
                stat["quizRank"] = idx + 1
            quiz_rankings[quiz_id] = user_scores
        return jsonify(quiz_rankings)

@bp.route('/quizzes', methods=['GET'])
@jwt_required()
def get_quizzes_admin():
        quizzes = Quiz.query.all()
        result = []
        for quiz in quizzes:
            result.append({
                "id": quiz.quiz_id,
                "name": quiz.quiz_name
            })
        return jsonify(result)

@bp.route('/userAnalytics/data', methods=['GET'])
@jwt_required()
def user_analytics_data():
    admin_user = get_jwt_identity()
    if admin_user != 'admin':
        return jsonify({'error': 'Unauthorized access'}), 403

    now = datetime.utcnow()
    seven_days_ago = now - timedelta(days=7)
    fourteen_days_ago = now - timedelta(days=14)

    # ---------- STATS ----------
    total_users = User.query.count()
    prev_total_users = User.query.filter(
        User.account_creation_date.between(fourteen_days_ago, seven_days_ago)
    ).count()
    total_users_change = ((total_users - prev_total_users) / prev_total_users * 100) if prev_total_users else 0.0

    active_users = User.query.filter(
        User.login_date != None,
        func.DATE(User.login_date) >= seven_days_ago.date()
    ).count()
    prev_active_users = User.query.filter(
        User.login_date != None,
        func.DATE(User.login_date).between(fourteen_days_ago.date(), seven_days_ago.date())
    ).count()
    active_users_change = ((active_users - prev_active_users) / prev_active_users * 100) if prev_active_users else 0.0

    quiz_users = db.session.query(Score.user_id).distinct().count()
    prev_quiz_users = db.session.query(Score.user_id).filter(
        Score.date.between(fourteen_days_ago, seven_days_ago)
    ).distinct().count()
    quiz_users_change = ((quiz_users - prev_quiz_users) / prev_quiz_users * 100) if prev_quiz_users else 0.0

    del_deact_requests = BasicSettings.query.filter(
        or_(
            BasicSettings.deactivation_request != None,
            BasicSettings.deletion_request != None
        )
    ).count()
    prev_requests = BasicSettings.query.filter(
        or_(
            BasicSettings.deactivation_request != None,
            BasicSettings.deletion_request != None
        ),
        BasicSettings.updation_time.between(fourteen_days_ago, seven_days_ago)
    ).count()
    requests_change = ((del_deact_requests - prev_requests) / prev_requests * 100) if prev_requests else 0.0

    # ---------- USERS ----------
    users_data = []
    users = User.query.all()
    for idx, user in enumerate(users, start=1):
        quiz_attempted = Score.query.filter_by(user_id=user.username).count()
        badges_count = Badges.query.filter_by(user_id=user.username).count()
        level = Level.query.filter_by(user_id=user.username).first()
        last_quiz_score = Score.query.filter_by(user_id=user.username).order_by(Score.date.desc()).first()
        last_active = last_quiz_score.date.strftime('%Y-%m-%d') if last_quiz_score else (user.login_date or "N/A")

        # Status logic: active if login_date within 7 days, else inactive
        try:
            login_date_obj = datetime.strptime(user.login_date, "%Y-%m-%d") if user.login_date else None
        except Exception:
            login_date_obj = None
        status = "inactive"
        if login_date_obj and login_date_obj >= seven_days_ago:
            status = "active"

        users_data.append({
            "id": idx,
            "username": user.username,
            "email": user.email_id,
            "accountCreation": user.account_creation_date.strftime('%Y-%m-%d') if user.account_creation_date and hasattr(user.account_creation_date, 'strftime') else (user.account_creation_date if user.account_creation_date else ""),
            "quizAttempted": quiz_attempted,
            "badges": badges_count,
            "lastActive": last_active,
            "level": level.level_name if level else "N/A",
            "status": status
        })

    # ---------- REQUESTS ----------
    request_users = BasicSettings.query.filter(
        or_(
            BasicSettings.deactivation_request != None,
            BasicSettings.deletion_request != None
        )
    ).all()

    requests_data = []
    for idx, setting in enumerate(request_users, start=1):
        user = User.query.get(setting.user_id)
        if setting.updation_time:
            if hasattr(setting.updation_time, "strftime"):
                request_date = setting.updation_time.strftime("%Y-%m-%d")
                days_left = max(0, (setting.updation_time + timedelta(days=7) - now).days)
            else:
                request_date = str(setting.updation_time)
                days_left = 0
        else:
            request_date = ""
            days_left = 0

        if setting.deletion_request:
            req_type = "Deletion"
            req_status = setting.deletion_request
        elif setting.deactivation_request:
            req_type = "Deactivation"
            req_status = setting.deactivation_request
        else:
            continue

        requests_data.append({
            "id": idx,
            "username": user.username if user else "",
            "email": user.email_id if user else "",
            "accountCreation": user.account_creation_date.strftime('%Y-%m-%d') if user and hasattr(user.account_creation_date, 'strftime') else (user.account_creation_date if user and user.account_creation_date else ""),
            "requestDate": request_date,
            "daysLeft": days_left,
            "type": req_type,
            "status": req_status
        })

    return jsonify({
        "stats": {
            "totalUsers": total_users,
            "totalUsersChange": round(total_users_change, 1),
            "activeUsers": active_users,
            "activeUsersChange": round(active_users_change, 1),
            "quizUsers": quiz_users,
            "quizUsersChange": round(quiz_users_change, 1),
            "delDeactRequests": f"{del_deact_requests:,}",
            "delDeactRequestsChange": round(requests_change, 1)
        },
        "users": users_data,
        "requests": requests_data
    })


@bp.route('/earnings', methods=['GET'])
@jwt_required()
def get_earnings():


    results = (
        db.session.query(
            Transaction.transaction_id,
            Transaction.amount,
            Transaction.timestamp,
            Transaction.order_id,
            Order.is_quiz,
            Quiz.quiz_name
        )
        .join(Order, Transaction.order_id == Order.order_id)
        .outerjoin(Quiz, Order.is_quiz == Quiz.quiz_id)
        .all()
    )

    earnings = [{
        "transaction_id": tx_id,
        "amount": float(amount),
        "timestamp": timestamp.isoformat() if timestamp else "",
        "order_id": order_id,
        "quiz_id": quiz_id,
        "quiz_name": quiz_name if quiz_name else "Deleted Quiz"
    } for tx_id, amount, timestamp, order_id, quiz_id, quiz_name in results]

    return jsonify(earnings)


@bp.route('/orders', methods=['GET'])
@jwt_required()
def get_orders():
    admin_user = get_jwt_identity()
    if admin_user != 'admin':
        return jsonify({'error': 'Unauthorized access'}), 403

    orders = (
        db.session.query(Order, Quiz.quiz_name)
        .outerjoin(Quiz, Order.is_quiz == Quiz.quiz_id)
        .all()
    )
    result = []
    for order, quiz_name in orders:
        result.append({
            "order_id": order.order_id,
            "quiz_id": order.is_quiz,
            "quiz_name": quiz_name if quiz_name else "Deleted Quiz",
            "status": order.order_status,
            "timestamp": order.timestamp.isoformat() if order.timestamp else "",
            "user_id": order.user_id
        })
    return jsonify(result)


@bp.route('/transactions', methods=['GET'])
@jwt_required()
def get_transactions():
        admin_user = get_jwt_identity()
        if admin_user != 'admin':
            return jsonify({'error': 'Unauthorized access'}), 403

        transactions = Transaction.query.all()
        result = []
        for tx in transactions:
            result.append({
                "transaction_id": tx.transaction_id,
                "order_id": tx.order_id,
                "amount": float(tx.amount),
                "status": tx.status,
                "payment_mode": tx.payment_mode,
                "timestamp": tx.timestamp.isoformat() if tx.timestamp else ""
            })
        return jsonify(result)


@bp.route('/overview', methods=['GET'])
@jwt_required()
def overview():
    from backend.models.models import (
        User, BasicProfile, Communications, Education, Record, Quiz, Points, Badges
    )

    admin_user = get_jwt_identity()
    if admin_user != 'admin':
        return jsonify({'error': 'Unauthorized access'}), 403

    # Profile Data
    users = User.query.options(joinedload(User.basic_profile)).all()
    profileDataList = []
    for user in users:
        bp = user.basic_profile[0] if user.basic_profile else None
        profileDataList.append({
            "id": user.username,
            "username": user.username,
            "email_id": user.email_id,
            "subscription": user.subscription,
            "account_creation_date": user.account_creation_date,
            "first_name": bp.first_name if bp else "",
            "last_name": bp.last_name if bp else "",
            "date_of_birth": bp.date_of_birth if bp else "",
            "gender": bp.gender if bp else "",
            "profile_picture": bp.profile_picture if bp else "",
        })

    # Communications Data
    comms = Communications.query.all()
    communicationsDataList = []
    for c in comms:
        communicationsDataList.append({
            "id": c.user_id,
            "username": c.user_id,
            "primary_phone_number": c.primary_phone_number,
            "primary_email_id": c.primary_email_id,
            "secondary_phone_number": c.secondary_phone_number,
            "secondary_email_id": c.secondary_email_id,
            "preferred_Mobile_of_communication": c.preferred_Mobile_of_communication,
            "preferred_email_of_communication": c.preferred_email_of_communication,
            "country_code": c.country_code,
            "alt_country_code": c.alt_country_code,
        })

    # Education Data
    educations = Education.query.all()
    educationDataList = []
    for e in educations:
        educationDataList.append({
            "id": e.user_id,
            "username": e.user_id,
            "education_level": e.education_level,
            "education_stream": e.education_stream,
            "education_institute": e.education_institute,
            "education_start_date": e.education_start_date,
            "education_end_date": e.education_end_date,
            "education_percentage": e.education_percentage,
        })

    # Quiz Records
    quizRecords = []
    all_records = Record.query.options(joinedload(Record.quiz), joinedload(Record.user)).all()
    scores = []
    user_question_count = {}
    for rec in all_records:
        quiz_name = rec.quiz.quiz_name if rec.quiz else ""
        username = rec.user.username if rec.user else ""
        if isinstance(rec.record, list):
            for child in rec.record:
                summary = child.get("summary", {})
                quizRecords.append({
                    "username": username,
                    "quiz_id": rec.quiz_id,
                    "quiz_name": quiz_name,
                    "date": summary.get("Date", ""),
                    "score": summary.get("total_score", 0),
                    "max_score": summary.get("max_score", 0),
                    "correct_answers": summary.get("correct", 0),
                    "wrong_answers": summary.get("incorrect", 0),
                })
                scores.append(summary.get("total_score", 0))
                # Count solved questions for level calculation
                if username:
                    user_question_count[username] = user_question_count.get(username, 0) + summary.get("total_questions", 0)
    averageScore = round(sum(scores) / len(scores), 2) if scores else 0
    highScore = max(scores) if scores else 0

    # Points Table
    points = Points.query.all()
    pointsDataList = []
    for p in points:
        pointsDataList.append({
            "id": p.user_id,
            "username": p.user_id,
            "total_points": p.total_points,
        })

    # Badges Table
    badges = Badges.query.all()
    badgesDataList = []
    for b in badges:
        badgesDataList.append({
            "badge_id": b.badge_id,
            "username": b.user_id,
            "badge_name": b.badge_name,
            "badge_description": b.badge_description,
        })

    # Level Table (calculated from total questions solved)
    levelDataList = []
    for user in users:
        username = user.username
        total_questions = user_question_count.get(username, 0)
        level_name = get_level_from_questions(total_questions)
        levelDataList.append({
            "id": username,
            "username": username,
            "level_name": level_name,
            "level_description": "",  # Add description if needed
        })

    # Quizzes for quiz rank analysis
    quizzes = Quiz.query.all()
    quizzes_list = [{"id": q.quiz_id, "name": q.quiz_name} for q in quizzes]

    quizRankData = []

    globalRankData = []

    return jsonify({
        "profileDataList": profileDataList,
        "communicationsDataList": communicationsDataList,
        "educationDataList": educationDataList,
        "quizRecords": quizRecords,
        "pointsDataList": pointsDataList,
        "badgesDataList": badgesDataList,
        "levelDataList": levelDataList,
        "averageScore": averageScore,
        "highScore": highScore,
        "quizzes": quizzes_list,
        "quizRankData": quizRankData,
        "globalRankData": globalRankData,
    })

@bp.route('/userAnalytics/approveRequest', methods=['POST'])
def approve_request():
    data = request.get_json()
    user= BasicSettings.query.filter_by(user_id=data.get("id")).first()
    user_id = user.user_id if user else None
    if user_id:
       
        return jsonify({"message": "Request approved"}), 200
    return jsonify({"error": "Invalid request"}), 400

@bp.route('/userAnalytics/rejectRequest', methods=['POST'])
def reject_request():
    data = request.get_json()
    user_id = data.get("id")
    if user_id:
        # Logic to reject the request
        return jsonify({"message": "Request rejected"}), 200
    return jsonify({"error": "Invalid request"}), 400






@bp.route('/Dashboard/helpsol', methods=['GET'])
@jwt_required()
def get_help_issues():
        admin_user = get_jwt_identity()
        if admin_user != 'admin':
            return jsonify({'error': 'Unauthorized access'}), 403

        helps = Help.query.order_by(desc(Help.status), desc(Help.help_id)).all()
        result = []
        for h in helps:
            result.append({
                "help_id": h.help_id,
                "help_subject": h.help_subject,
                "help_description": h.help_description,
                "help_needed_name": h.help_needed_name,
                "help_needed_email": h.help_needed_email,
                "status": h.status,
                "created_at": getattr(h, "created_at", None)
            })
        return jsonify(result), 200

@bp.route('/Dashboard/reply', methods=['POST'])
@jwt_required()
def reply_help_issue():
        admin_user = get_jwt_identity()
        if admin_user != 'admin':
            return jsonify({'error': 'Unauthorized access'}), 403

        data = request.get_json()
        help_id = data.get('help_id')
        status = data.get('status')
        message = data.get('message')
        subject = data.get('subject')
        email = data.get('email')

        help_issue = Help.query.filter_by(help_id=help_id).first()
        send_text_email(subject, [email], message)
        if not help_issue:
            return jsonify({'error': 'Help issue not found'}), 404

        # Update status
        if status:
            help_issue.status = status
            db.session.commit()

   

        return jsonify({'message': 'Reply sent and status updated'}), 200




@bp.route('/search', methods=['GET'])
@jwt_required()
def admin_search():
    admin_user = get_jwt_identity()
    if admin_user != 'admin':
        return jsonify({'error': 'Unauthorized access'}), 403

    q = request.args.get('q', '').strip()
    if not q:
        return jsonify({'users': [], 'quizzes': [], 'subjects': [], 'chapters': []})

    # User search (by username or name)
    users = User.query.filter(
        (User.username.ilike(f"%{q}%")) | (User.email_id.ilike(f"%{q}%"))
    ).all()
    user_results = []
    for u in users:
        name = ""
        if u.basic_profile and len(u.basic_profile) > 0:
            bp = u.basic_profile[0]
            name = f"{bp.first_name or ''} {bp.last_name or ''}".strip()
        user_results.append({
            "id": u.username,
            "username": u.username,
            "name": name if name else u.username
        })

    # Quiz search (by quiz_name)
    quizzes = Quiz.query.filter(Quiz.quiz_name.ilike(f"%{q}%")).all()
    quiz_results = [
        {"id": quiz.quiz_id, "title": quiz.quiz_name}
        for quiz in quizzes
    ]

    # Subject search (by subject_name)
    subjects = Subject.query.filter(Subject.subject_name.ilike(f"%{q}%")).all()
    subject_results = [
        {"id": s.subject_id, "name": s.subject_name}
        for s in subjects
    ]

    # Chapter search (by chapter_name)
    chapters = Chapter.query.filter(Chapter.chapter_name.ilike(f"%{q}%")).all()
    chapter_results = [
        {"id": c.chapter_id, "name": c.chapter_name}
        for c in chapters
    ]

    return jsonify({
        "users": user_results,
        "quizzes": quiz_results,
        "subjects": subject_results,
        "chapters": chapter_results
    })