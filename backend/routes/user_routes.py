from flask import Blueprint, request, jsonify
import os
import uuid
import random
from datetime import datetime
from werkzeug.security import generate_password_hash, check_password_hash
from backend.models.models import Notification, User, BasicProfile, Communications, Education, SocialEngagement, BasicSettings, UserActivity, Privacy, Help, Record
from backend.utlis import send_otp
from backend.extensions import redis_client
from backend.extensions import db,redis_client


from flask_jwt_extended import get_jwt, jwt_required, get_jwt_identity,create_access_token

bp = Blueprint("user_routes", __name__, url_prefix="/user")



@bp.route('/notifications', methods=['GET'])
@jwt_required()
def get_notifications():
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
def mark_notifications_read():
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

@bp.route('/search-data', methods=['GET'])
@jwt_required()
def search_results():
    user = get_jwt_identity()
    if not user:
        return jsonify({"message": "Unauthorized"}), 401

    quiz_list = Quiz.query.all()
    purchased_quiz_ids = [o.is_quiz for o in Order.query.filter_by(user_id=user).all()]

    results = []

    for q in quiz_list:
        quiz_status = q.status.strip().lower()     
        quiz_price = q.premium.strip().lower()       

        is_free = quiz_price == "free"
        is_purchased = q.quiz_id in purchased_quiz_ids

        # Allow quiz to appear if it's either active or free
        if quiz_status != "active" and  is_free:
            continue

        premium_status = "Free" if is_free or is_purchased else "Premium"

        name = (
            f"{q.quiz_name} - "
            f"{q.chapter.subject.subject_name if q.chapter and q.chapter.subject else 'No Subject'} - "
            f"{q.chapter.chapter_name if q.chapter else 'No Chapter'} - "
            f"{q.chapter.subject.subject_level if q.chapter and q.chapter.subject else 'No Level'}"
        )

        results.append({
            "id": q.quiz_id,
            "name": name,
            "premium": premium_status
        })

    return jsonify(results)


@bp.route("/commonIssues", methods=["POST"])
def commonissues():
    data = request.get_json()
    print(data)
    existing_help = Help.query.filter_by(help_needed_email=data['email']).first()
    
    if not existing_help or existing_help.status == "Resolved":
        new_help = Help(
        help_id=str(uuid.uuid4()),
        help_subject=data.get('option', 'General Inquiry'),
        help_description=data.get('comments', ''),
        help_needed_email=data.get('email', ''),
        status="Pending",
        help_needed_name='Anonymous',
        )
        try:
            db.session.add(new_help)
            db.session.commit()
            return jsonify({"message": "Issue submitted successfully."})
        except Exception as e:
            db.session.rollback()
            return jsonify({"message": f"Error submitting issue: {str(e)}"})

    if existing_help and existing_help.status == "Pending":
        return jsonify({"message": f"Issue already exists and is pending. Token ID: {existing_help.help_id}"})

    return jsonify({"message": "Error processing request."})

@bp.route("/register", methods=["POST"])
def register():
    data = request.get_json()
    action = data.get("action")
    email = data.get("email", "").lower()
    username = data.get("username")
    password = data.get("password")
    otp = data.get("otp")

    if action == "register":
        if not username or not email or not password:
            return jsonify({"message": "Missing required fields."}), 400

        if User.query.filter_by(email_id=email).first() or User.query.filter_by(username=username).first():
            return jsonify({"message": "Email or username already registered."}), 400

        hashed_password = generate_password_hash(password)
        otp_code = str(random.randint(100000, 999999))
        redis_client.setex(f"otp:{email}", 300, otp_code)
        redis_client.hset(f"temp_user:{email}", mapping={
            "username": username,
            "password": hashed_password,
            "email_id": email
        })
        redis_client.expire(f"temp_user:{email}", 600)
        
        try:
            send_otp(email, otp_code)
            return jsonify({"success": True, "message": "OTP sent to email."}), 200
        except Exception as e:
            return jsonify({"message": f"Failed to send OTP: {str(e)}"}), 500

    elif action == "verify-otp":
        if not otp:
            return jsonify({"message": "OTP is required."}), 400
        stored_otp = redis_client.get(f"otp:{email}")
        if not stored_otp:
            return jsonify({"message": "OTP expired or not found."}), 400
        if stored_otp != otp:
            return jsonify({"message": "Invalid OTP."}), 401

        user_data = redis_client.hgetall(f"temp_user:{email}")
        if not user_data:
            return jsonify({"message": "User session expired, please register again."}), 400
        
        try:
            new_user = User(
                username=user_data["username"],
                email_id=user_data["email_id"],
                password=user_data["password"],
                subscription='free',
    
                account_creation_date=datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
 
            )
            noti = Notification(
                user_id=user_data["username"],
                message="🎉 Welcome to IQArena! Your account has been created successfully. Let's get started!"
            )
            user_count = User.query.count()
            admin_noti = Notification(
                user_id='admin',
                message=f"🎉 New user registered: {user_data['username']}, Total Traffic: {user_count}"
            )
            db.session.add(new_user)
            db.session.add(noti)
            db.session.add(admin_noti)
            db.session.commit()
            redis_client.delete(f"otp:{email}")
            redis_client.delete(f"temp_user:{email}")
            return jsonify({"success": True, "message": "User registered successfully!"}), 200
        except Exception as e:
            db.session.rollback()
            print(str(e))
            return jsonify({"message": f"Error registering user: {str(e)}"}), 500

    elif action == "resend-otp":
        user_data = redis_client.hgetall(f"temp_user:{email}")
        if not user_data:
            return jsonify({"message": "User not found or session expired."}), 404
        
        new_otp = str(random.randint(100000, 999999))
        redis_client.setex(f"otp:{email}", 300, new_otp)
        try:
            send_otp(email, new_otp)
            return jsonify({"success": True, "message": "OTP resent successfully!"}), 200
        except Exception as e:
            return jsonify({"message": f"Failed to resend OTP: {str(e)}"}), 500

    else:
        return jsonify({"message": "Invalid action."}), 400
    
@bp.route("/login", methods=["POST"])
def login():
    data = request.get_json()
    print(data)
    if not data or "email" not in data or "password" not in data:
        return jsonify({"message": "Invalid request data."}), 400
    
    user = User.query.filter_by(email_id=data["email"]).first()
    
    if user and check_password_hash(user.password, data["password"]):   

        access_token = create_access_token(identity=user.username, fresh=True, expires_delta=timedelta(days=1),additional_claims={"email": user.email_id, "role": "user"})
        print(access_token)
        user.login_date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        noti = Notification(
            user_id=user.username,
            message="🎉 Welcome back! You have successfully logged in."
        )
        db.session.add(noti)
        db.session.commit()
        return jsonify({"success": True, "access_token": access_token, "user": user.username}), 200
    
    return jsonify({"message": "Invalid credentials"}), 401




@bp.route('<username>/quiz/<quizid>/pay', methods=['POST'])
@jwt_required()
def payment(username, quizid):
        current_user = get_jwt_identity()
        if current_user != username:
            return jsonify({"message": "Unauthorized"}), 403

        data = request.json
        amount = data.get('amount')
        payment_mode = data.get('payment_mode', 'unknown')

        if not amount:
            return jsonify({"message": "Amount is required"}), 400

        try:
            # Create Order
            order = Order(
                order_id=str(uuid.uuid4()),
                order_status='Completed',
                user_id=username,
                quiz_id=quizid,
                is_quiz=quizid
            )
            db.session.add(order)
            db.session.flush()  # To get order_id for transaction FK
            noti = Notification(
                user_id=username,
                message=f"🎈✨🎉 Order created successfully for quiz {quizid}. Amount: {amount}. Payment mode: {payment_mode}"
            )
            # Create Transaction
            transaction = Transaction(
                transaction_id=str(uuid.uuid4()),
                order_id=order.order_id,
                amount=amount,
                status='Success',
                payment_mode=payment_mode
            )
            noti = Notification(
                user_id=username,
                message=f"💰 Payment of {amount} was successful for quiz {quizid}. Let's keep learning!"
            )
            db.session.add(transaction)
            db.session.add(noti)

            # Link transaction to order
            order.transaction_id = transaction.transaction_id

            db.session.commit()
            return jsonify({"message": "Payment successful", "order_id": order.order_id, "transaction_id": transaction.transaction_id}), 200
        except Exception as e:
            db.session.rollback()
            return jsonify({"message": f"Payment failed: {str(e)}"}), 500






@bp.route('/forgotPassword', methods=['POST'])
def forgot_password():
    data = request.json
    action = data.get("action")
    user = User.query.filter_by(email_id=data['email']).first()
    if action == 'forgot-password':
        # Retrieve the user from the database

        if not user:
            return jsonify({"success": False, "message": "User does not exist."})

        # If user exists, send OTP
        otp = str(random.randint(100000, 999999))
        redis_client.setex(f"otp:{data['email']}", 300, otp)
        send_otp(data['email'], otp)  # Simulate email sending
        return jsonify({"success": True, "message": "OTP sent successfully."})

    elif action == "reset-password":
        password = data.get("password")
        
        # Ensure password is provided
        if not password:
            return jsonify({"success": False, "message": "Password is required."}), 400
        
        # Hash the password before saving to the database
        hashed_password = generate_password_hash(password)
        user.password = hashed_password
        
        try:
            noti = Notification(
                user_id=user.username,
                message="🔒 Oops! It looks like you forgot your password. It has been successfully reset.. Let's keep learning!"
            )
            db.session.add(noti)
            db.session.commit()
            return jsonify({"success": True, "message": "Password reset successfully."})
        except Exception as e:
            db.session.rollback()
            return jsonify({"success": False, "message": f"Error resetting password: {str(e)}"})

    elif action == "verify-otp":
        otp = data.get("otp")
        
        # Verify OTP
        stored_otp = redis_client.get(f"otp:{data['email']}")
        if stored_otp != otp:
            return jsonify({"success": False, "message": "Invalid OTP."}), 400
        
        return jsonify({"success": True, "message": "OTP verified successfully. "})
    

    elif action == 'resend-otp':
        otp = str(random.randint(100000, 999999))
        redis_client.setex(f"otp:{data['email']}", 300, otp)
        send_otp(data['email'], otp)  # Simulate email sending
        return jsonify({"success": True, "message": "OTP resent successfully."})
    
    return jsonify({"success": False, "message": "Invalid action."}), 400






# Get Profile
@bp.route('/dashboard/profile', methods=['GET'])
@jwt_required()
def get_profile():
    
    current_user_identity = get_jwt_identity()
    username = current_user_identity
    
    # Fetch user and related data

    user = User.query.filter_by(username=username).first()
    if not user:
        return jsonify({'error': 'User not found'}), 404

    profile = BasicProfile.query.filter_by(user_id=username).first()
    communication = Communications.query.filter_by(user_id=username).first()
    edu = Education.query.filter_by(user_id=username).first()
    social_record = SocialEngagement.query.filter_by(user_id=username).first()
    # Collect all updation_time fields
    timestamps = []
    if profile and profile.updation_time:
        timestamps.append(profile.updation_time)
    if communication and communication.updation_time:
        timestamps.append(communication.updation_time)
    if edu and edu.updation_time:
        timestamps.append(edu.updation_time)
    if social_record and social_record.updation_time:
        timestamps.append(social_record.updation_time)

    # Fetch other models and their updation_time
    basic_settings = BasicSettings.query.filter_by(user_id=username).first()
    user_activity = UserActivity.query.filter_by(user_id=username).first()
    privacy = Privacy.query.filter_by(user_id=username).first()

    if basic_settings and basic_settings.updation_time:
        timestamps.append(basic_settings.updation_time)
    if user_activity and user_activity.updation_time:
        timestamps.append(user_activity.updation_time)
    if privacy and privacy.updation_time:
        timestamps.append(privacy.updation_time)

    # Find the latest timestamp
    latest_update = max(timestamps) if timestamps else ''

    if not profile:
        return jsonify({'error': 'User not found'}), 404

    return jsonify({
    "AccountCreationDate": user.account_creation_date or '',
    "LastUpdated": latest_update or '',
    'personal': {
        'firstname': profile.first_name or '',
        'lastname': profile.last_name or '',
        'dob': profile.date_of_birth or '',
        'gender': profile.gender or '',
        'username': username or '',
    },
    'Image':{
        'subject_image': profile.profile_picture if profile else '',
    },
    'communication': {
    'PrimaryMail': user.email_id if user else '',
    'AltMail': communication.secondary_email_id if communication else '',
    'PrimaryNum': communication.primary_phone_number if communication else '',
    'AltNum': communication.secondary_phone_number if communication else '',
    'pre_mobile': communication.preferred_Mobile_of_communication if communication else '',
    'pre_mail': communication.preferred_email_of_communication if communication else '',
    'CountryCode': communication.country_code if communication else '',
    'AltCountryCode': communication.alt_country_code if communication else '',
    },
    'education': 
        {
            'level': edu.education_level if edu else '',
            'stream': edu.education_stream if edu else '',
            'institute': edu.education_institute if edu else '',
            'startYear': edu.education_start_date if edu else '',
            'endYear': edu.education_end_date if edu else '',
            'percentage': edu.education_percentage if edu else ''
        }   # Handling multiple education records
    ,
    'social': social_record.social_media_link if social_record else []
})


# Create Profile
@bp.route('/dashboard/profile', methods=['POST', 'PUT'])
@jwt_required()
def create_profile():
    current_user_identity = get_jwt_identity()
    username = current_user_identity
    # Ensure the user exists
    data = request.get_json()
    if not data:
        return jsonify({'error': 'No data provided'}), 400

    subject_image_filename = None
    if "Image" in data :
        print("Image data found in request")
        subject_image_filename = data['Image'].get('subject_image', '')
        profile = BasicProfile.query.filter_by(user_id=username).first()
        if profile :
            profile.profile_picture = subject_image_filename
            noti=Notification(
                user_id=username,
                message="👌 Huraah! Your profile picture updated"
            )
            db.session.add(noti)
        else:
            profile = BasicProfile(
                profile_picture=subject_image_filename,
                user_id=username,
            )
            noti=Notification(
                user_id=username,
                message="👌 Huraah! Your profile picture created successfully"
            )
            db.session.add(noti)
            db.session.add(profile)
            

    # Create or update Basic Profile
    if 'personal' in data:
        personal_data = data['personal']
        profile = BasicProfile.query.filter_by(user_id=username).first()
        

        if profile:
            # Update
            profile.first_name = personal_data.get('firstname')
            profile.last_name = personal_data.get('lastname')
            profile.date_of_birth = personal_data.get('dob')
            profile.gender = personal_data.get('gender')
             
            noti=Notification(
                user_id=username,
                message="👌 Huraah! Your personal information updated successfully"
            )
            db.session.add(noti)
        else:
            # Create
            profile = BasicProfile(
                user_id=username,
                first_name=personal_data.get('firstname'),
                last_name=personal_data.get('lastname'),
                date_of_birth=personal_data.get('dob'),
                gender=personal_data.get('gender'),  
                
            )
            noti=Notification(
                user_id=username,
                message="👌 Huraah! Your personal information created successfully"
            )
            db.session.add(noti)
            db.session.add(profile)

    # Create or update Communication details
    if 'communication' in data:
        comm_data = data['communication']
        comm = Communications.query.filter_by(user_id=username).first()

        if comm:
            comm.primary_email_id = comm_data.get('PrimaryMail')
            comm.secondary_email_id = comm_data.get('AltMail')
            comm.primary_phone_number = comm_data.get('PrimaryNum')
            comm.secondary_phone_number = comm_data.get('AltNum')
            comm.preferred_Mobile_of_communication = comm_data.get('pre_mobile')
            comm.preferred_email_of_communication = comm_data.get('pre_mail')
            comm.country_code = comm_data.get('CountryCode')
            comm.alt_country_code = comm_data.get('AltCountryCode')

            noti=Notification(
                user_id=username,
                message="👌 Huraah! Your communication details updated successfully"
            )
            db.session.add(noti)
        else:
            comm = Communications(
                user_id=username,
                primary_email_id=comm_data.get('PrimaryMail'),
                secondary_email_id=comm_data.get('AltMail'),
                primary_phone_number=comm_data.get('PrimaryNum'),
                secondary_phone_number=comm_data.get('AltNum'),
                preferred_Mobile_of_communication=comm_data.get('pre_mobile'),
                preferred_email_of_communication=comm_data.get('pre_mail'),
                country_code=comm_data.get('CountryCode'),
                alt_country_code=comm_data.get('AltCountryCode')
            )
            noti=Notification(
                user_id=username,
                message="👌 Huraah! Your communication details created successfully"
            )
            db.session.add(noti)
            db.session.add(comm)

    # Create or update Education
    if 'education' in data:
        edu_data = data['education']
        edu = Education.query.filter_by(user_id=username).first()
        
        if edu:
            edu.education_level = edu_data.get('level')
            edu.education_stream = edu_data.get('stream')
            edu.education_institute = edu_data.get('institute')
            edu.education_start_date = edu_data.get('startYear')
            edu.education_end_date = edu_data.get('endYear')
            edu.education_percentage = edu_data.get('percentage')
            noti=Notification(
                user_id=username,
                message="👌 Huraah! Your education details updated successfully"
            )
            db.session.add(noti)
        else:
            edu = Education(
                user_id=username,
                education_level=edu_data.get('level'),
                education_stream=edu_data.get('stream'),
                education_institute=edu_data.get('institute'),
                education_start_date=edu_data.get('startYear'),
                education_end_date=edu_data.get('endYear'),
                education_percentage=edu_data.get('percentage')
            )
            noti=Notification(
                user_id=username,
                message="👌 Huraah! Your education details created successfully"
            )
            db.session.add(noti)
            db.session.add(edu)

   
    if 'links' in data:
        social_data_list = data['links']  

        social_record = SocialEngagement.query.filter_by(user_id=username).first()

        if social_record:
            social_record.social_media_link = social_data_list
            social_record.updation_time = datetime.utcnow()
            noti=Notification(
                user_id=username,
                message="👌 Huraah! Your social media links updated successfully"
            )
            db.session.add(noti)
        else:
            new_social_entry = SocialEngagement(
            user_id=username,
            social_media_link=social_data_list,
            updation_time=datetime.utcnow()
            )
            noti=Notification(
                user_id=username,
                message="👌 Huraah! Your social media links created successfully"
            )
            db.session.add(noti)
            db.session.add(new_social_entry)


    db.session.commit()
    return jsonify({'message': 'Profile updated successfully'}), 200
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

@bp.route('/Dashboard/settings', methods=['GET'])
@jwt_required()
def get_user_settings():
    current_user_identity = get_jwt_identity()
    username = current_user_identity
    # Ensure the user exists
    user = User.query.filter_by(username=username).first()
    basic_settings = BasicSettings.query.filter_by(user_id=username).first()
    user_activity = UserActivity.query.filter_by(user_id=username).first()
    privacy = Privacy.query.filter_by(user_id=username).first()
    # Ensure the user exists
    user = User.query.filter_by(username=username).first()
    if not user:
        return jsonify({'message': 'User not found'}), 404

    settings = {
        'basic_settings': {
            'default_screen_mode': basic_settings.default_screen_mode if basic_settings else ''
        },
        'user_activity': {
            'daily_reminder': user_activity.daily_reminder == "1" if user_activity else False,
            'daily_reminder_time': user_activity.daily_reminder_time if user_activity else '',
            'monthly_activity_report': user_activity.monthly_activity_report == "1" if user_activity else False
        },
        'privacy': {
            'profile_visibility': privacy.profile_visibility == "1" if privacy else False,
            'two_step_authentication': privacy.two_factor_authentication == "1" if privacy else False
        }
    }

    return jsonify(settings), 200


@bp.route('/Dashboard/settings', methods=['POST', 'PUT', 'DELETE'])
@jwt_required()
def user_settings():
    current_user_identity = get_jwt_identity()
    username = current_user_identity
    # Ensure the user exists
    user = User.query.filter_by(username=username).first()
    basic_settings = BasicSettings.query.filter_by(user_id=username).first()
    user_activity = UserActivity.query.filter_by(user_id=username).first()
    privacy = Privacy.query.filter_by(user_id=username).first()
    data = request.get_json() if request.method in ['POST', 'PUT'] else None


    if request.method == 'DELETE':
        if not user:
            return jsonify({'message': 'User not found'}), 404
        db.session.delete(user)
        if basic_settings:
            db.session.delete(basic_settings)
        if user_activity:
            db.session.delete(user_activity)
        if privacy:
            db.session.delete(privacy)
        db.session.commit()
        return jsonify({'message': 'User settings deleted successfully'}), 200

    elif request.method in ['POST', 'PUT']:
        if not user:
            return jsonify({'message': 'User not found'}), 404
        if not data:
            return jsonify({'message': 'No data provided'}), 400

        # Handle specific actions
        action = data.get('action')
        
        if action == 'change_password':
            old_password = data.get('old_password')
            new_password = data.get('new_password')
            if not user.check_password(old_password):
                return jsonify({'message': 'Incorrect old password'}), 403
            user.set_password(new_password)
            noti = Notification(
                user_id=username,
                message="👌 Huraah! Your password has been changed successfully"
            )
            db.session.add(noti)
            db.session.commit()
            return jsonify({'message': 'Password changed successfully'}), 200

        elif action == 'deactivate_account':
            email = data.get('email')
            if email != user.email_id:
                return jsonify({'message': 'Email does not match'}), 400
            if basic_settings:
                basic_settings.deactivation_request = 'requested'
                db.session.commit()
            return jsonify({'message': f'Deactivation request noted for {email}'}), 200

        elif action == 'delete_account':
            username_input = data.get('username')
            password = data.get('password')
            if username_input != username or not user.check_password(password):
                return jsonify({'message': 'Invalid credentials'}), 403
            if basic_settings:
                basic_settings.deletion_request = 'requested'
                db.session.commit()
            return jsonify({'message': 'Deletion request noted'}), 200

        elif action == 'monthly_report':
            month = data.get('month')

            return jsonify({'message': f'Monthly report requested for {month}'}), 200

        # Default settings update if no action is provided
        basic_settings_data = data.get('basic_settings', {})
        user_activity_data = data.get('user_activity', {})
        privacy_data = data.get('privacy', {})

        # Update or create settings
        if basic_settings:
            basic_settings.default_screen_mode = basic_settings_data.get('default_screen_mode', basic_settings.default_screen_mode)
            basic_settings.updation_time = datetime.utcnow()
            noti = Notification(
                user_id=username,
                message="👌 Huraah! Your basic settings updated successfully"
            )
            db.session.add(noti)
        else:
            basic_settings = BasicSettings(
                user_id=username,
                default_screen_mode=basic_settings_data.get('default_screen_mode', ''),
                updation_time=datetime.utcnow()
            )
            noti = Notification(
                user_id=username,
                message="👌 Huraah! Your basic settings created successfully"
            )
            db.session.add(noti)

            db.session.add(basic_settings)

        if user_activity:
            user_activity.daily_reminder = user_activity_data.get('daily_reminder', user_activity.daily_reminder)
            user_activity.daily_reminder_time = user_activity_data.get('daily_reminder_time', user_activity.daily_reminder_time)
            user_activity.monthly_activity_report = user_activity_data.get('monthly_activity_report', user_activity.monthly_activity_report)
            user_activity.updation_time = datetime.utcnow()
            noti = Notification(
                user_id=username,
                message="👌 Huraah! Your user activity settings updated successfully"
            )
            db.session.add(noti)
        else:
            user_activity = UserActivity(
                user_id=username,
                daily_reminder=user_activity_data.get('daily_reminder', ''),
                daily_reminder_time=user_activity_data.get('daily_reminder_time', ''),
                monthly_activity_report=user_activity_data.get('monthly_activity_report', ''),
                updation_time=datetime.utcnow()
            )
            noti = Notification(
                user_id=username,
                message="👌 Huraah! Your user activity settings created successfully"
            )
            db.session.add(noti)
            db.session.add(user_activity)

        if privacy:
            privacy.profile_visibility = privacy_data.get('profile_visibility', privacy.profile_visibility)
            privacy.two_factor_authentication = privacy_data.get('two_step_authentication', privacy.two_factor_authentication)
            privacy.two_factor_authentication_method = privacy_data.get('two_factor_authentication_method', privacy.two_factor_authentication_method)
            privacy.updation_time = datetime.utcnow()
        else:
            privacy = Privacy(
                user_id=username,
                profile_visibility=privacy_data.get('profile_visibility', ''),
                two_factor_authentication=privacy_data.get('two_step_authentication', ''),
                two_factor_authentication_method=privacy_data.get('two_factor_authentication_method', ''),
                updation_time=datetime.utcnow()
            )
            noti = Notification(
                user_id=username,
                message="👌 Huraah! Your privacy settings created successfully"
            )
            db.session.add(noti)
            db.session.add(privacy)

        db.session.commit()
        return jsonify({'message': 'User settings updated successfully'}), 200

   

from datetime import timedelta

@bp.route("/logout", methods=["POST"])
@jwt_required()
def logout():
    current_user_identity = get_jwt_identity()
  
   
    jti = get_jwt()["jti"]
    

    redis_client.setex(f"jti:{jti}", timedelta(hours=1), "revoked")
    
    return jsonify({"message": "Logout successful."}), 200


@bp.route('/dashboard/data', methods=['GET'])
@jwt_required()
def get_dashboard_data():
    current_user_identity = get_jwt_identity()
    user = User.query.filter_by(username=current_user_identity).first()
    basic_profile = BasicProfile.query.filter_by(user_id=current_user_identity).first()
    communications = Communications.query.filter_by(user_id=current_user_identity).first()
    education = Education.query.filter_by(user_id=current_user_identity).first()
    records = Record.query.filter_by(user_id=current_user_identity).all()
    point = Points.query.filter_by(user_id=current_user_identity).first()
    badges = Badges.query.filter_by(user_id=current_user_identity).all()
    total_questions = 0
    total_correct = 0
    total_incorrect = 0
    items = []

   
    def get_latest_attempt(attempts):
        if not attempts:
            return None
        def get_attempt_date(attempt):
            summary = attempt.get('summary', {})
            date_str = summary.get('Date') or summary.get('date') or attempt.get('Date') or attempt.get('date')
            try:
                return parse_date(date_str) if date_str else datetime.min
            except Exception:
                return datetime.min
        return max(attempts, key=get_attempt_date)

  
    for record_item in records:
        quiz = record_item.quiz  # Access related Quiz object
        subject = quiz.chapter.subject if quiz and quiz.chapter and quiz.chapter.subject else None
        latest_attempt = get_latest_attempt(record_item.record)
        if latest_attempt:
            summary = latest_attempt.get('summary', {})
            date_str = summary.get('Date') or summary.get('date') or latest_attempt.get('Date') or latest_attempt.get('date') or ""
        else:
            summary = {}
            date_str = ""
        items.append({
            "title": quiz.quiz_name if quiz else "No Title",
            "username": record_item.user_id if record_item else "Unknown",
            "quiz_id": record_item.quiz_id if record_item else "N/A",
            "image": subject.subject_image if subject else "",
            "date": date_str,
        })
        # Sum up all attempts for stats
        for attempt in record_item.record:
            summary = attempt.get('summary', {})
            total_questions += summary.get('total_questions', 0)
            total_correct += summary.get('correct', 0)
            total_incorrect += summary.get('incorrect', 0)

    # Calculate user rank based on total_score (descending)
    all_records = Record.query.all()
    user_rank = 0
    user_total_score = 0
    for record_item in records:
        for attempt in record_item.record:
            summary = attempt.get('summary', {})
            user_total_score += summary.get('total_score', 0)
    rank_list = []
    for rec in all_records:
        rec_score = 0
        for attempt in rec.record:
            summary = attempt.get('summary', {})
            rec_score += summary.get('total_score', 0)
        rank_list.append((rec.user_id, rec_score))
    rank_list.sort(key=lambda x: x[1], reverse=True)
    for idx, (uid, _) in enumerate(rank_list):
        if uid == current_user_identity:
            user_rank = idx + 1
            break
    else:
        user_rank = len(rank_list) + 1

    return jsonify({
        'personal': {
            "name": (
                ((basic_profile.first_name or "") + " " + (basic_profile.last_name or ""))
                if basic_profile else ""
            ),
            "dob": basic_profile.date_of_birth if basic_profile else "",
            "country_code": communications.country_code if communications else "",
            "mobile_number": communications.primary_phone_number if communications else "",
            "email": user.email_id if user else "",
            "college": education.education_institute if education else "",
            "branch": education.education_stream if education else "",
            "rank": user_rank,
            "point": point.total_points if point else 0,
            "level": get_level_from_questions(total_questions),
            "badges": len(badges),
            "quiz": len(records),
            "question": total_questions,
            "correct": total_correct,
            "incorrect": total_incorrect,
            "profile_picture": basic_profile.profile_picture if basic_profile else "",
        },
        "items": items,
    }), 200

from backend.models.models import Score, Points, Level, Badges, Quiz
from sqlalchemy import func
from collections import defaultdict
from datetime import datetime, timedelta
from calendar import monthrange
from dateutil.parser import parse as parse_date
from backend.models.models import Order, Transaction

@bp.route('/badges', methods=['GET'])
@jwt_required()
def get_badges():
    current_user_identity = get_jwt_identity()
 
    user_badges = Badges.query.filter_by(user_id=current_user_identity).all()
    points = Points.query.filter_by(user_id=current_user_identity).first()
    result = [
        {
            "id": badge.badge_id,
            "name": badge.badge_name,
            "description": badge.badge_description,
            "points": points.total_points if points else 0
        }
        for badge in user_badges
    ]
    return jsonify(result)


@bp.route('/stats', methods=['GET'])
@jwt_required()
def get_stats():
    current_user_identity = get_jwt_identity()
    total_correct = 0
    record= Record.query.filter_by(user_id=current_user_identity).all()
    for record_item in record:
        for attempt in record_item.record:
            summary = attempt.get('summary', {})
            correct = summary.get('correct', 0)
            total_correct += correct
    print(total_correct)

    return jsonify({
        "correctAnswers": total_correct,
       
    })

@bp.route('/attempts', methods=['GET'])
@jwt_required()
def get_attempts():
    current_user_identity = get_jwt_identity()
    attempts = Record.query.filter_by(user_id=current_user_identity).all()
    quiz = Quiz.query.all()
    totalQuiz = len(quiz)
    attemptedQuiz = len(attempts)
    totalQuestions = 0
    totalCorrect = 0
    totalIncorrect = 0
    totalSkipped = 0
    for attempt in attempts:
        for record in attempt.record:
            summary = record.get('summary', {})
            totalQuestions += summary.get('total_questions', 0)
            totalCorrect += summary.get('correct', 0)
            totalIncorrect += summary.get('incorrect', 0)
            totalSkipped += summary.get('skipped', 0)
    attemptHistory = []
    for attempt in attempts:
        attemptHistory.append({
            "quiz_id": attempt.quiz_id,
            "user_id": attempt.user_id,
            "subjectName": attempt.quiz.chapter.subject.subject_name if attempt.quiz.chapter and attempt.quiz.chapter.subject else 'N/A',
            "chapterName": attempt.quiz.chapter.chapter_name if attempt.quiz.chapter else 'N/A',
            "quizName": attempt.quiz.quiz_name if attempt.quiz else 'N/A',
        })
    return jsonify({
        "totalQuiz": totalQuiz,
        "attemptedQuiz": attemptedQuiz,
        "totalQuestions": totalQuestions,
        "totalCorrect": totalCorrect,
        "totalIncorrect": totalIncorrect,
        "totalSkipped": totalSkipped,
        "attemptHistory": attemptHistory
    }), 200


   




@bp.route('/global-rank', methods=['GET'])
@jwt_required()
def global_rank():
      
        users = User.query.all()
        user_stats = []
        for user in users:
            username = user.username
            records = Record.query.filter_by(user_id=username).all()
            total_score = 0
            total_questions = 0
            quiz_attempted =  sum(len(rec.record) for rec in records)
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
def quiz_rank():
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
                    "quizAttempted": len(rec.record),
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
def get_quizzes():
        quizzes = Quiz.query.all()
        result = []
        for quiz in quizzes:
            result.append({
                "id": quiz.quiz_id,
                "name": quiz.quiz_name
            })
        return jsonify(result)


@bp.route('/grid-data', methods=['GET'])
@jwt_required()
def get_grid_data():
    """
    API endpoint: /user/grid-data?year=<year>
    Accepts an optional 'year' query parameter (integer).
    Returns a JSON with 'gridData' (weeks x days) and 'monthStart' (month label positions).
    """
    user_id = get_jwt_identity()
    year = request.args.get('year', type=int)
    if not year:
        year = datetime.utcnow().year

    records = Record.query.filter_by(user_id=user_id).all()
    date_quiz_map = defaultdict(lambda: defaultdict(list))

    for record in records:
        quiz_id = record.quiz_id
        for attempt in record.record:
            summary = attempt.get('summary', {})
            attempt_date = summary.get('date') or summary.get('Date') or ''
            if not attempt_date:
                continue
            attempt_date = attempt_date[:10]
            if not attempt_date.startswith(str(year)):
                continue
            date_quiz_map[attempt_date][quiz_id].append(summary)

    # Build a map: date -> stats
    stats_by_date = {}
    for date in date_quiz_map:
        quiz_attempted = len(date_quiz_map[date])
        correct = 0
        incorrect = 0
        questions = 0
        highest_score = 0
        for quiz_id, attempts in date_quiz_map[date].items():
            for summary in attempts:
                correct += summary.get('correct', 0)
                incorrect += summary.get('incorrect', 0)
                questions += summary.get('total_questions', 0)
                highest_score = max(highest_score, summary.get('total_score', 0))
        stats_by_date[date] = {
            'date': date,
            'quizAttempted': quiz_attempted,
            'correct': correct,
            'incorrect': incorrect,
            'questions': questions,
            'highestScore': highest_score
        }

    # Prepare grid: weeks x days (Sun-Sat), fill missing days with zeros
    # Find first and last day of the year
    first_day = datetime(year, 1, 1)
    last_day = datetime(year, 12, 31)
    # Find the first Sunday before or on Jan 1
    start = first_day - timedelta(days=first_day.weekday() + 1) if first_day.weekday() != 6 else first_day
    # Find the last Saturday after or on Dec 31
    end = last_day + timedelta(days=(5 - last_day.weekday()) % 7 + 1)

    grid = []
    current = start
    week = []
    month_start = []
    prev_month = None
    while current <= end:
        date_str = current.strftime("%Y-%m-%d")
        day_stats = stats_by_date.get(date_str, {
            'date': date_str,
            'quizAttempted': 0,
            'correct': 0,
            'incorrect': 0,
            'questions': 0,
            'highestScore': 0
        })
        # Mark the start of a month for label
        if current.day == 1 or (prev_month is not None and current.month != prev_month):
            month_start.append(len(grid))
        prev_month = current.month
        week.append(day_stats)
        if len(week) == 7:
            grid.append(week)
            week = []
        current += timedelta(days=1)
    if week:
        grid.append(week)

    return jsonify({'gridData': grid, 'monthStart': month_start}), 200