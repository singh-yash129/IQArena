from datetime import date
from flask import Blueprint, jsonify, request
from numpy import record
from backend.models.models import Order, Quiz, Record,Notification
from backend.utlis import save_base64_image
from backend.extensions import db


bp = Blueprint('quiz_routes', __name__, url_prefix='/quiz')



@bp.route('/user/<username>/quiz', methods=['GET'])
def quiz_collection(username):
    quizzes = Quiz.query.all()

    if not quizzes:
        return jsonify({"message": f"No quizzes found for user {username}"}), 404

    quiz_list = []
    chapter_list = []
    subject_list = []

    chapter_ids = set()
    subject_ids = set()
    attempted=[]
    order= []
    ord= Order.query.filter_by(user_id=username).all()
    if ord:
        for o in ord:
            order.append(o.quiz_id)
    records = Record.query.filter_by(user_id=username).all()
    if records:
        for record in records:
            if record.quiz_id not in attempted:
                attempted.append(record.quiz_id)
    
    for quiz in quizzes:
        chapter = quiz.chapter
        subject = chapter.subject if chapter else None

        # Build quiz dictionary
        quiz_dict = {
            "id": quiz.quiz_id,
            "title": quiz.quiz_name,
            "description": quiz.quiz_description,
            "date": quiz.date.isoformat() if quiz.date else None,
            "timing": quiz.timing,
            "premium": quiz.premium,
            "status": quiz.status,
            "price": quiz.price,
            "chapter": {
                "id": chapter.chapter_id,
                "name": chapter.chapter_name,
                "description": chapter.chapter_description
            } if chapter else None,
            "subject": {
                "id": subject.subject_id,
                "name": subject.subject_name,
                "description": subject.subject_description,
                "image": subject.subject_image,
                "level": subject.subject_level
            } if subject else None
        }
        quiz_list.append(quiz_dict)

        # Add unique chapters
        if chapter and chapter.chapter_id not in chapter_ids:
            chapter_list.append({
                "id": chapter.chapter_id,
                "name": chapter.chapter_name,
                "description": chapter.chapter_description
            })
            chapter_ids.add(chapter.chapter_id)

        # Add unique subjects
        if subject and subject.subject_id not in subject_ids:
            subject_list.append({
                "id": subject.subject_id,
                "name": subject.subject_name,
                "description": subject.subject_description,
                "image": subject.subject_image,
                "level": subject.subject_level
            })
            subject_ids.add(subject.subject_id)

    return jsonify({
        "message": f"Quiz collection data for user {username}",
        "quizzes": quiz_list,
        "chapters": chapter_list,
        "subjects": subject_list,
        "attempted": attempted,
        "order": order  
    }), 200


@bp.route('/user/<username>/quiz/<string:quiz_id>', methods=['GET'])
def quiz_detail(username, quiz_id):
    quiz = Quiz.query.get(quiz_id)
    if not quiz:
        return jsonify({"message": f"Quiz with ID {quiz_id} not found for user {username}"}), 404

    chapter = quiz.chapter
    subject = chapter.subject if chapter else None


    question_count = len(quiz.questions) if quiz.questions else 0

    quiz_detail = {
        "id": quiz.quiz_id,
        "title": quiz.quiz_name,
        "description": quiz.quiz_description if quiz.quiz_description else "    No description available",
        "date": quiz.date.isoformat() if quiz.date else None,
        "duration": quiz.timing,
        "premium": quiz.premium,
        "status": quiz.status.upper(),
        "price": quiz.price,
        "question_count": question_count,
        "chapter": {
            "id": chapter.chapter_id,
            "chapter_name": chapter.chapter_name,
            "description": chapter.chapter_description if chapter.chapter_description else "No description available",
        } if chapter else None,
        "subject": {
            "id": subject.subject_id,
            "subject_name": subject.subject_name,
            "description": subject.subject_description if subject.subject_description else "No description available",
            "image": subject.subject_image,
            "level": subject.subject_level
        } if subject else None
    }

    return jsonify({
        "message": f"Quiz detail for user {username}",
        "quiz": quiz_detail
  
    }), 200


@bp.route('/user/<username>/quiz/<string:quiz_id>/questions', methods=['GET'])
def quiz_questions(username, quiz_id):
    quiz = Quiz.query.get(quiz_id)
    if not quiz:
        return jsonify({"message": f"Quiz with ID {quiz_id} not found for user {username}"}), 404

    chapter = quiz.chapter
    subject = chapter.subject if chapter else None

    # Serialize questions if they exist and are SQLAlchemy objects
    question_count = len(quiz.questions) if quiz.questions else 0

    quiz_detail = {
        "id": quiz.quiz_id,
        "title": quiz.quiz_name,
        "description": quiz.quiz_description if quiz.quiz_description else "    No description available",
        "date": quiz.date.isoformat() if quiz.date else None,
        "duration": quiz.timing,
        "premium": quiz.premium,
        "status": quiz.status.upper(),
        "price": quiz.price,
        "question_count": question_count,
        "chapter": {
            "id": chapter.chapter_id,
            "chapter_name": chapter.chapter_name,
            "description": chapter.chapter_description if chapter.chapter_description else "No description available",
        } if chapter else None,
        "subject": {
            "id": subject.subject_id,
            "subject_name": subject.subject_name,
            "description": subject.subject_description if subject.subject_description else "No description available",
            "image": subject.subject_image,
            "level": subject.subject_level
        } if subject else None,
        "questions": [
            {
                "id": question.question_id,
                "text": question.question_text,
                "options": [
                    {"label": "A", "text": question.option_A},
                    {"label": "B", "text": question.option_B},
                    {"label": "C", "text": question.option_C},
                    {"label": "D", "text": question.option_D}
                ],
                "correct_options": question.correct_options,
                "correct_answer": question.correct_answer,
                "type": question.question_type,
                "level": question.question_level
            } for question in quiz.questions
        ] if quiz.questions else []

    }

    return jsonify({
        "message": f"Quiz detail for user {username}",
        "quiz": quiz_detail
  
    }), 200


@bp.route('/user/<username>/quiz/<string:quiz_id>/submit', methods=['POST', 'PUT'])
def submit_quiz(username, quiz_id):
    data = request.get_json()

    results = data.get('results', [])
    summary = data.get('summary', {})
    timestamp = summary.get('Date')

    if not timestamp:
        return jsonify({"error": "Missing 'Date' in summary"}), 400

    # Create the attempt entry
    attempt_entry = {
        "timestamp": timestamp,
        "results": results,
        "summary": summary
    }

    # Fetch existing record
    existing_record = Record.query.filter_by(user_id=username, quiz_id=quiz_id).first()

    if existing_record:
        # Append new attempt to existing record list
        noti=Notification(
            user_id=username,
            message=f"Quiz {quiz_id} submitted successfully with new attempt, Well done sir!; Practice makes perfect! 🎉"
        )
        db.session.add(noti)
        record_data = existing_record.record if existing_record.record else []
        record_data.append(attempt_entry)
        existing_record.record = record_data
    else:
        # Create new record with first attempt
        new_record = Record(
            user_id=username,
            quiz_id=quiz_id,
            record=[attempt_entry]
        )
        noti=Notification(
            user_id=username,
            message=f"Quiz {quiz_id} submitted successfully, Well done sir!; Practice makes perfect! 🎉"
        )
        admin_noti = Notification(
            user_id='admin',
            message=f"🚀 Heads up! {username} just conquered quiz (ID: {quiz_id}). Time to check out their latest adventure! 🌟"
        )
        db.session.add(noti)
        db.session.add(admin_noti)
        db.session.add(new_record)

    db.session.commit()

    return jsonify({"message": f"Quiz {quiz_id} submitted successfully for user {username}"}), 200



@bp.route('/user/<string:username>/quiz/<string:quiz_id>/result', methods=['GET'])
def quiz_result(username, quiz_id):
    # Fetch the quiz result for the user
    quiz = Quiz.query.get(quiz_id)
    result = Record.query.filter_by(user_id=username, quiz_id=quiz_id).first()
    if not result:
        return jsonify({"message": f"No result found for quiz {quiz_id} for user {username}"}), 404

    # Sort the record by summary['Date'] in ascending order (ISO format)
    sorted_record = sorted(
        result.record if result.record else [],
        key=lambda x: x.get('summary', {}).get('Date', '')
    )

    return jsonify({
        "message": f"Quiz result for user {username}",
        "record": sorted_record,
        "quiz_id": result.quiz_id,
        "user_id": result.user_id,
        "quiz_title": quiz.quiz_name,
        "duration": int(quiz.timing),
    }), 200
from datetime import datetime
@bp.route('/user/<string:username>/quiz/<string:quiz_id>/visit', methods=['POST'])
def visit_quiz(username, quiz_id):
    quiz = Quiz.query.get(quiz_id)
    if not quiz:
        return jsonify({"message": f"Quiz with ID {quiz_id} not found for user {username}"}), 404

    # Check if the quiz has already been visited
    if username in quiz.visited:
        return jsonify({"message": f"Quiz {quiz_id} has already been visited by user {username}"}), 200
    data= username+'-'+datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    # Add the username to the visited list
    quiz.visited.append(data)
    admin_noti = Notification(
        user_id='admin',
        message=f"🚀 Heads up! {username} just visited quiz (ID: {quiz_id}). Time to check out their latest adventure! 🌟"
    )
    db.session.add(admin_noti)
    db.session.commit()

    return jsonify({"message": f"Quiz {quiz_id} visited successfully by user {username}"}), 200