from backend.app import app, celery
from backend.utlis import send_email_reminder
from backend.models.models import BasicProfile, User, UserActivity, Communications, Score
from datetime import datetime, timedelta
import pytz
from backend.tasks.reminder_tasks import process_user_records
from datetime import datetime
from backend.models.models import db, Record, User, Quiz, Score, Points, Level, Badges


@celery.task
def process_user_records_task():
    """
    Processes user records to calculate scores, update points, and levels.
    This task is designed to be run periodically to keep user data up-to-date.
    """
    with app.app_context():
        from backend.tasks.reminder_tasks import process_user_records
        process_user_records()
        print("User records processed successfully.")

@celery.task
def send_daily_reminders():
    """
    Sends daily reminders to users based on their activity and preferred time.
    """
    with app.app_context():
        ist_timezone = pytz.timezone('Asia/Kolkata')
        current_time_utc = datetime.now(pytz.utc)
        current_time_ist = current_time_utc.astimezone(ist_timezone)

        users_with_reminders = (
            User.query.join(UserActivity)
            .filter(
                (UserActivity.daily_reminder == '1') | 
                (UserActivity.daily_reminder == True)
            )
            .all()
        )

        if not users_with_reminders:
            print("No users with daily reminders enabled.")
            return

        for user in users_with_reminders:
            user_activity = None
            if hasattr(user, "user_activity"):
                if isinstance(user.user_activity, list):
                    user_activity = user.user_activity[0] if user.user_activity else None
                else:
                    user_activity = user.user_activity

            if user_activity and user_activity.daily_reminder_time:
                try:
                    preferred_time_str = user_activity.daily_reminder_time.strip()
                    preferred_hour, preferred_minute = map(int, preferred_time_str.split(':'))

                    preferred_reminder_dt_ist = current_time_ist.replace(
                        hour=preferred_hour,
                        minute=preferred_minute,
                        second=0,
                        microsecond=0
                    )

                    time_diff = abs((current_time_ist - preferred_reminder_dt_ist).total_seconds())
                    if time_diff > 300:
                        continue

                    communication = Communications.query.filter_by(user_id=user.username).first()
                    if not communication:
                        continue

                    preferred_email = communication.preferred_email_of_communication
                    to_email = (
                        user.email_id if preferred_email == 'mail1' else
                        communication.secondary_email_id if preferred_email == 'mail2' else
                        user.email_id or communication.primary_email_id
                    )

                    if not to_email:
                        continue
                    basic = BasicProfile.query.filter_by(user_id=user.username).first()
                    subject = "Quiz App Daily Reminder"
                    message = (
                        f"""
                        <html>
                        <head>
                            <style>
                                body {{
                                    font-family: 'Segoe UI', Arial, sans-serif;
                                    background: #f4f8fb;
                                    color: #222;
                                    margin: 0;
                                    padding: 0;
                                }}
                                .reminder-container {{
                                    max-width: 540px;
                                    margin: 36px auto;
                                    background: #fff;
                                    border-radius: 14px;
                                    box-shadow: 0 6px 24px rgba(0,0,0,0.10);
                                    padding: 36px 32px;
                                    border: 1px solid #e3e9f0;
                                }}
                                .header {{
                                    text-align: center;
                                    margin-bottom: 22px;
                                }}
                                .header h1 {{
                                    color: #007bff;
                                    margin: 0;
                                    font-size: 2.2em;
                                    letter-spacing: 1.2px;
                                }}
                                .greeting {{
                                    font-size: 1.15em;
                                    margin-bottom: 20px;
                                }}
                                .cta {{
                                    background: linear-gradient(90deg, #007bff 0%, #00c6ff 100%);
                                    color: #fff;
                                    padding: 14px 0;
                                    border-radius: 7px;
                                    text-align: center;
                                    font-size: 1.13em;
                                    margin: 28px 0 20px 0;
                                    text-decoration: none;
                                    display: block;
                                    font-weight: 600;
                                    letter-spacing: 0.6px;
                                    box-shadow: 0 2px 8px rgba(0,123,255,0.08);
                                    transition: background 0.2s;
                                }}
                                .cta:hover {{
                                    background: linear-gradient(90deg, #0056b3 0%, #007bff 100%);
                                }}
                                .motivation {{
                                    background: #f0f7ff;
                                    border-left: 4px solid #007bff;
                                    padding: 12px 18px;
                                    margin: 18px 0;
                                    font-size: 1.05em;
                                    color: #0056b3;
                                    border-radius: 5px;
                                }}
                                .footer {{
                                    font-size: 1em;
                                    color: #888;
                                    text-align: center;
                                    margin-top: 28px;
                                }}
                            </style>
                        </head>
                        <body>
                            <div class="reminder-container">
                                <div class="header">
                                    <h1>🌟 Quiz App Daily Reminder 🌟</h1>
                                </div>
                                <div class="greeting">
                                    Hello <b>{basic.first_name} {basic.last_name}</b>,
                                </div>
                                <p>
                                    We hope you're having a fantastic day!<br>
                                    <span style="color:#007bff; font-weight:600;">Your journey to knowledge continues</span> — don’t forget to challenge yourself with today’s quizzes and unlock new achievements.
                                </p>
                                <div class="motivation">
                                    “Success is the sum of small efforts, repeated day in and day out.”<br>
                                    <span style="font-size:0.98em;">— Robert Collier</span>
                                </div>
                                <a href="http://127.0.0.1:5000/" class="cta">  🚀 Take Today’s Quiz Now</a>

                                <p>
                                    Stay consistent, keep learning, and watch your progress soar.<br>
                                    <b>Log in</b> and make today count!
                                </p>
                                <div class="footer">
                                    With enthusiasm,<br>
                                    <b>The Quiz App Team</b><br>
                                    <span style="font-size:0.95em;">Need help? Reply to this email or visit our <a href="127.0.0.1:5000/user/commonIssues" style="color:#007bff;text-decoration:underline;">Support Center</a>.</span>
                                </div>
                            </div>
                        </body>
                        </html>
                        """
                    )

                    send_email_reminder(to_email, subject, message)
                    print(f"[SENT] {user.username} at {current_time_ist.strftime('%H:%M:%S')} to {to_email}")

                except Exception as e:
                    print(f"[ERROR] {user.username} — {e}")
                    continue



from backend.models.models import (
    User, BasicProfile, Communications, Education, SocialEngagement, BasicSettings,
    UserActivity, Privacy, Points, Badges, Record, Quiz
)

@celery.task
def generate_and_send_monthly_report():
 
    with app.app_context():
        users = User.query.join(UserActivity).filter(
            (UserActivity.monthly_activity_report == '1') | (UserActivity.monthly_activity_report == True)
        ).all()

        now = datetime.now(pytz.utc)
        first_day_current_month = now.replace(day=1, hour=0, minute=0, second=0, microsecond=0)
        last_day_last_month = first_day_current_month - timedelta(microseconds=1)
        first_day_last_month = last_day_last_month.replace(day=1)

        def get_level_from_questions(q):
            levels = [
                (1, 10, "Level 1"), (11, 30, "Level 2"), (31, 50, "Level 3"), (51, 70, "Level 4"),
                (71, 90, "Level 5"), (91, 110, "Level 6"), (111, 130, "Solver"), (131, 300, "Pro"),
                (301, 500, "Expert"), (501, 1000, "Master"), (1001, 2000, "Legend"), (2001, 5000, "Ultra Legend")
            ]
            for min_q, max_q, lvl in levels:
                if min_q <= q <= max_q:
                    return lvl
            return "Beginner"

        for user in users:
            user_id = user.username
            # --- Fetching Data ---
            basic_profile = BasicProfile.query.filter_by(user_id=user_id).first()
            communications = Communications.query.filter_by(user_id=user_id).first()
            education = Education.query.filter_by(user_id=user_id).first()
            basic_settings = BasicSettings.query.filter_by(user_id=user_id).first()
            user_activity = UserActivity.query.filter_by(user_id=user_id).first()
            privacy = Privacy.query.filter_by(user_id=user_id).first()
            points = Points.query.filter_by(user_id=user_id).first()
            badges = Badges.query.filter_by(user_id=user_id).all()
            records = Record.query.filter_by(user_id=user_id).all()

            # --- Quiz Stats Calculation ---
            total_score = 0
            total_questions = 0
            highest_score = 0
            quiz_names = []
            quizzes_visited = set()
            attempts_this_month = []
            quiz_attempted = 0
            total_correct = 0
            total_incorrect = 0
            total_skipped = 0
            total_time = 0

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
                    highest_score = max(highest_score, current_score)
                    total_correct += summary.get('correct', 0)
                    total_incorrect += summary.get('incorrect', 0)
                    total_skipped += summary.get('skipped', 0)
                    total_time += summary.get('total_time_taken', 0)
                    quiz_attempted += 1

                    timestamp_str = attempt.get('timestamp') or summary.get('Date')
                    if not timestamp_str:
                        continue
                    try:
                        attempt_time = datetime.fromisoformat(timestamp_str.replace("Z", "+00:00"))
                    except Exception:
                        continue
                    if not (first_day_last_month <= attempt_time <= last_day_last_month):
                        continue

                    attempts_this_month.append({
                        "quiz": quiz.quiz_name if quiz else "N/A",
                        "chapter": quiz.chapter.chapter_name if quiz and quiz.chapter else "N/A",
                        "subject": quiz.chapter.subject.subject_name if quiz and quiz.chapter and quiz.chapter.subject else "N/A",
                        "score": summary.get("total_score", 0),
                        "max_score": summary.get("max_score", 0),
                        "correct": summary.get("correct", 0),
                        "incorrect": summary.get("incorrect", 0),
                        "skipped": summary.get("skipped", 0),
                        "time": summary.get("total_time_taken", 0),
                        "date": attempt_time.strftime("%Y-%m-%d %H:%M"),
                    })

            average_score = total_score / quiz_attempted if quiz_attempted > 0 else 0
            accuracy = (total_correct / total_questions * 100) if total_questions else 0

            # --- Rank Calculation ---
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

            # --- Stylish HTML Report ---
            def safe(val): return val if val is not None else "N/A"
            badge_list = "".join(
                f"<li>🏅 <strong>{b.badge_name}</strong>: {b.badge_description}</li>" for b in badges
            ) or "<li>No badges earned yet.</li>"

            quiz_details_html = "<h2>📘 Quiz Attempt Details</h2><ul>"
            if attempts_this_month:
                for a in attempts_this_month:
                    quiz_details_html += f"""
                    <li>
                        <strong>Quiz:</strong> {a['quiz']}<br>
                        <strong>Subject:</strong> {a['subject']}<br>
                        <strong>Chapter:</strong> {a['chapter']}<br>
                        <strong>Score:</strong> {a['score']} / {a['max_score']}<br>
                        <strong>Correct:</strong> {a['correct']} |
                        <strong>Incorrect:</strong> {a['incorrect']} |
                        <strong>Skipped:</strong> {a['skipped']}<br>
                        <strong>Time:</strong> {a['time']} sec<br>
                        <strong>Date:</strong> {a['date']}
                    </li>
                    """
                quiz_details_html += "</ul>"
            else:
                quiz_details_html = "<p>No quiz activity recorded last month.</p>"

            html_report = (f"""
            <html>
            <head>
                <style>
                    body {{
                        font-family: 'Segoe UI', Arial, sans-serif;
                        background: linear-gradient(120deg, #f5f7fb 0%, #e3e9f0 100%);
                        color: #222;
                        margin: 0;
                        padding: 0;
                    }}
                    .container {{
                        max-width: 800px;
                        margin: 32px auto;
                        background: #fff;
                        border-radius: 16px;
                        box-shadow: 0 8px 32px rgba(0,0,0,0.10);
                        padding: 40px 36px;
                        border: 1px solid #e3e9f0;
                    }}
                    h1, h2 {{
                        color: #007bff;
                        margin-bottom: 12px;
                    }}
                    ul {{
                        list-style: none;
                        padding-left: 0;
                    }}
                    li {{
                        padding: 8px 0;
                        border-bottom: 1px dashed #e3e9f0;
                        font-size: 15px;
                    }}
                    .section {{
                        margin-top: 36px;
                    }}
                    .profile-card {{
                        background: #f0f7ff;
                        border-left: 5px solid #007bff;
                        padding: 18px 24px;
                        border-radius: 8px;
                        margin-bottom: 24px;
                    }}
                    .badge-list {{
                        display: flex;
                        flex-wrap: wrap;
                        gap: 10px;
                    }}
                    .badge-list li {{
                        background: #eaf6ff;
                        border-radius: 6px;
                        padding: 6px 14px;
                        margin: 0;
                        border: none;
                        font-size: 14px;
                    }}
                    .footer {{
                        font-size: 1em;
                        color: #888;
                        text-align: center;
                        margin-top: 32px;
                    }}
                </style>
            </head>
            <body>
                <div class="container">
                    <h1>📅 Monthly Report – {first_day_last_month.strftime('%B %Y')}</h1>
                    <div class="profile-card">
                        <strong>Hello {safe(basic_profile.first_name)} {safe(basic_profile.last_name)}!</strong><br>
                        <span style="font-size:1.08em;">Here is your personalized quiz & profile summary for last month.</span>
                    </div>
                    <div class="section">
                        <h2>👤 Profile Overview</h2>
                        <ul>
                            <li><strong>Username:</strong> {user.username}</li>
                            <li><strong>Email:</strong> {user.email_id}</li>
                            <li><strong>Subscription:</strong> {safe(user.subscription)}</li>
                            <li><strong>Account Created:</strong> {safe(user.account_creation_date)}</li>
                            <li><strong>Provider:</strong> {safe(user.provider)}</li>
                            <li><strong>Last Login:</strong> {safe(user.login_date)}</li>
                        </ul>
                    </div>
                    <div class="section">
                        <h2>🎓 Education</h2>
                        <ul>
                            <li><strong>Level:</strong> {safe(education.education_level) if education else "N/A"}</li>
                            <li><strong>Stream:</strong> {safe(education.education_stream) if education else "N/A"}</li>
                            <li><strong>Institute:</strong> {safe(education.education_institute) if education else "N/A"}</li>
                            <li><strong>Start Date:</strong> {safe(education.education_start_date) if education else "N/A"}</li>
                            <li><strong>End Date:</strong> {safe(education.education_end_date) if education else "N/A"}</li>
                            <li><strong>Percentage:</strong> {safe(education.education_percentage) if education else "N/A"}</li>
                        </ul>
                    </div>
                    <div class="section">
                        <h2>📱 Communications</h2>
                        <ul>
                            <li><strong>Primary Phone:</strong> {safe(communications.primary_phone_number) if communications else "N/A"}</li>
                            <li><strong>Primary Email:</strong> {safe(communications.primary_email_id) if communications else "N/A"}</li>
                            <li><strong>Secondary Phone:</strong> {safe(communications.secondary_phone_number) if communications else "N/A"}</li>
                            <li><strong>Secondary Email:</strong> {safe(communications.secondary_email_id) if communications else "N/A"}</li>
                        </ul>
                    </div>
                    <div class="section">
                        <h2>📈 Quiz Performance</h2>
                        <ul>
                            <li><strong>Rank:</strong> {rank}</li>
                            <li><strong>Level:</strong> {level}</li>
                            <li><strong>Total Quizzes Attempted:</strong> {quiz_attempted}</li>
                            <li><strong>Unique Quizzes Visited:</strong> {len(quizzes_visited)}</li>
                            <li><strong>Highest Score:</strong> {highest_score}</li>
                            <li><strong>Average Score:</strong> {average_score:.2f}</li>
                            <li><strong>Accuracy:</strong> {accuracy:.2f}%</li>
                            <li><strong>Total Time Spent:</strong> {total_time} sec</li>
                        </ul>
                    </div>
                    <div class="section">
                        <h2>🏅 Badges</h2>
                        <ul class="badge-list">{badge_list}</ul>
                    </div>
                    {quiz_details_html}
                    <div class="section">
                        <h2>🔒 Privacy & Settings</h2>
                        <ul>
                            <li><strong>Profile Visibility:</strong> {"Visible" if privacy and privacy.profile_visibility == '1' else "Hidden"}</li>
                            <li><strong>2FA Enabled:</strong> {"Yes" if privacy and privacy.two_factor_authentication == '1' else "No"}</li>
                            <li><strong>2FA Method:</strong> {safe(privacy.two_factor_authentication_method) if privacy else "N/A"}</li>
                            <li><strong>Default Screen Mode:</strong> {safe(basic_settings.default_screen_mode) if basic_settings else "N/A"}</li>
                        </ul>
                    </div>
                    <div class="section">
                        <h2>💡 Activity & Points</h2>
                        <ul>
                            <li><strong>Daily Reminder:</strong> {"Enabled" if user_activity and user_activity.daily_reminder == '1' else "Disabled"}</li>
                            <li><strong>Reminder Time:</strong> {safe(user_activity.daily_reminder_time) if user_activity else "N/A"}</li>
                            <li><strong>Monthly Report:</strong> {"Enabled" if user_activity and user_activity.monthly_activity_report == '1' else "Disabled"}</li>
                            <li><strong>Total Points:</strong> {points.total_points if points else "N/A"}</li>
                        </ul>
                    </div>
                    <div class="footer">
                        <p>Keep learning and challenging yourself! 🚀<br>
                        Warm regards,<br><strong>🧠 Quiz App Team</strong></p>
                        <span style="font-size:0.95em;">Need help? Reply to this email or visit our <a href="127.0.0.1:5000/user/commonIssues" style="color:#007bff;text-decoration:underline;">Support Center</a>.</span>
                    </div>
                </div>
            </body>
            </html>
            """)
                    

            preferred_email = communications.preferred_email_of_communication
            to_email = (
                    user.email_id if preferred_email == 'mail1' else
                    communications.secondary_email_id if preferred_email == 'mail2' else
                    user.email_id or communications.primary_email_id
            )
            # --- Send Email ---
            subject=f"🧾 Your Monthly Report – {first_day_last_month.strftime('%B %Y')}",

            send_email_reminder(to_email, subject, html_report)

          
            print(f"[SENT] Monthly report to {user.username} at {now.strftime('%Y-%m-%d %H:%M:%S')} to {to_email}")



@celery.task
def publish_later():
    with app.app_context():
        today = datetime.now().date()

        quizzes = Quiz.query.filter(Quiz.publish_date.isnot(None)).all()

        for quiz in quizzes:
            date_str = quiz.publish_date.strip() if quiz.publish_date else None

            if date_str:
                try:
                    publish_date = datetime.strptime(date_str, "%Y-%m-%d").date()
                    if publish_date == today:
                        quiz.status = 'Active'
                except ValueError:
                    print(f"⚠️ Invalid date format for quiz {quiz.quiz_id}: {date_str}")

        db.session.commit()
        print("Publish later task completed. Quizzes updated based on publish date.")


@celery.task
def last_active():
    with app.app_context():
        today_str = datetime.now().strftime("%Y-%m-%d")
        users = User.query.all()
        for user in users:
            if not user.login_date or str(user.login_date)[:10] != today_str:
                # Send notification email
              
                subject = "Quiz App Login Reminder"
                message = f"""
                <html>
                <head>
                    <style>
                        body {{
                            font-family: 'Segoe UI', Arial, sans-serif;
                            background: #f4f8fb;
                            color: #222;
                            margin: 0;
                            padding: 0;
                        }}
                        .reminder-container {{
                            max-width: 540px;
                            margin: 36px auto;
                            background: #fff;
                            border-radius: 14px;
                            box-shadow: 0 6px 24px rgba(0,0,0,0.10);
                            padding: 36px 32px;
                            border: 1px solid #e3e9f0;
                        }}
                        .header {{
                            text-align: center;
                            margin-bottom: 22px;
                        }}
                        .header h1 {{
                            color: #007bff;
                            margin: 0;
                            font-size: 2.2em;
                            letter-spacing: 1.2px;
                        }}
                        .greeting {{
                            font-size: 1.15em;
                            margin-bottom: 20px;
                        }}
                        .cta {{
                            background: linear-gradient(90deg, #007bff 0%, #00c6ff 100%);
                            color: #fff;
                            padding: 14px 0;
                            border-radius: 7px;
                            text-align: center;
                            font-size: 1.13em;
                            margin: 28px 0 20px 0;
                            text-decoration: none;
                            display: block;
                            font-weight: 600;
                            letter-spacing: 0.6px;
                            box-shadow: 0 2px 8px rgba(0,123,255,0.08);
                            transition: background 0.2s;
                        }}
                        .cta:hover {{
                            background: linear-gradient(90deg, #0056b3 0%, #007bff 100%);
                        }}
                        .footer {{
                            font-size: 1em;
                            color: #888;
                            text-align: center;
                            margin-top: 28px;
                        }}
                    </style>
                </head>
                <body>
                    <div class="reminder-container">
                        <div class="header">
                            <h1>👋 We Missed You!</h1>
                        </div>
                        <div class="greeting">
                            Hello <b>Sir !</b>,
                        </div>
                        <p>
                            It looks like you haven't logged in today.<br>
                            <span style="color:#007bff; font-weight:600;">Come back and continue your learning journey!</span>
                        </p>
                        <a href="http://127.0.0.1:5000/" class="cta">🚀 Log In & Take Today's Quiz</a>
                        <div class="footer">
                            With enthusiasm,<br>
                            <b>The Quiz App Team</b><br>
                            <span style="font-size:0.95em;">Need help? Reply to this email or visit our <a href="127.0.0.1:5000/user/commonIssues" style="color:#007bff;text-decoration:underline;">Support Center</a>.</span>
                        </div>
                    </div>
                </body>
                </html>
                """
                communications = Communications.query.filter_by(user_id=user.username).first()
                preferred_email = communications.preferred_email_of_communication if communications else None
                to_email = (
                    user.email_id if preferred_email == 'mail1' else
                    communications.secondary_email_id if preferred_email == 'mail2' else
                    user.email_id or (communications.primary_email_id if communications else None)
                )
                if to_email:
                    send_email_reminder(to_email, subject, message)
                    print(f"[NOTIFIED] {user.username} for not logging in today to {to_email}")
                # Update login_date to now
                user.login_date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        db.session.commit()
        print("Last active check completed and notifications sent if needed.")

