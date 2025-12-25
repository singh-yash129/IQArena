from datetime import datetime
from backend.models.models import db, Record, User, Quiz, Score, Points, Level, Badges

def get_level_by_question_count(total_questions):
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
    for min_q, max_q, level_name in levels:
        if min_q <= total_questions <= max_q:
            return level_name
    return "Unranked"


def process_user_records():
    records = Record.query.all()
    for record in records:
        user_id = record.user_id
        user = User.query.get(user_id)
        quiz = Quiz.query.get(record.quiz_id)
        chapter_id = quiz.chapter_id if quiz else None

        if not record.record:
            continue

        # Delete existing Score, Points, Level, Badges for this user
        Score.query.filter_by(user_id=user_id).delete()
        Points.query.filter_by(user_id=user_id).delete()
        Level.query.filter_by(user_id=user_id).delete()
        Badges.query.filter_by(user_id=user_id).delete()
        db.session.commit()

        total_correct = 0
        total_questions = 0
        total_score = 0

        for attempt in record.record:
            summary = attempt.get('summary', {})
            correct = summary.get('correct', 0)
            incorrect = summary.get('incorrect', 0)
            skipped = summary.get('skipped', 0)
            date_str = summary.get('Date')
            date = datetime.fromisoformat(date_str.replace('Z', '')) if date_str else datetime.utcnow()

            total_correct += correct
            total_questions += correct + incorrect + skipped
            quiz_score = correct * 100
            total_score += quiz_score

            score_entry = Score(
                score=quiz_score,
                user_id=user_id,
                quiz_id=record.quiz_id,
                chapter_id=chapter_id,
                correct_answers=correct,
                wrong_answers=incorrect,
            )
            db.session.add(score_entry)

        # Insert Points
        points_entry = Points(
            point_id=f"points_{user_id}",
            total_points=str(total_score),
            user_id=user_id
        )
        db.session.add(points_entry)

        # Level calculation based on total attempted questions
        level_name = get_level_by_question_count(total_questions)
        level_entry = Level(
            level_id=f"level_{user_id}",
            level_name=level_name,
            level_description=f"Achieved {level_name}",
            user_id=user_id
        )
        db.session.add(level_entry)

        # Badges (Examples)
        if total_correct >= 1:
            badge = Badges(
                badge_id=f"badge_{user_id}_first_correct",
                badge_name="First Correct",
                badge_description="Got your first correct answer!",
                user_id=user_id
            )
            db.session.add(badge)

        if total_correct >= 10:
            badge = Badges(
                badge_id=f"badge_{user_id}_deca_correct",
                badge_name="Deca Correct",
                badge_description="10 correct answers achieved!",
                user_id=user_id
            )
            db.session.add(badge)

    db.session.commit()
