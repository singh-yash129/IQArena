from backend.extensions import db
from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime
from sqlalchemy import event
import os


class User(db.Model,UserMixin):
    __tablename__ = 'users'
    username = db.Column(db.String, primary_key=True, nullable=False, unique=True)
    email_id = db.Column(db.String, nullable=False, unique=True)
    subscription = db.Column(db.String, nullable=False)
    password = db.Column(db.String, nullable=False)
    account_creation_date=db.Column(db.String,nullable=False,default=datetime.utcnow().strftime)
    provider=db.Column(db.String)
    login_date=db.Column(db.String)
    notifications = db.relationship("Notification", back_populates="user", cascade="all, delete-orphan")
    orders = db.relationship("Order", back_populates="user", cascade="all, delete-orphan")

    def set_password(self, password):
        self.password = (generate_password_hash(password))

    def check_password(self, password):
        return check_password_hash(self.password, password)
    
    def get_id(self):
        return self.username 
    
    def __repr__(self):
        return f"<User {self.username}>"




class BasicProfile(db.Model):
    __tablename__='basic_profile'
    user_id=db.Column(db.String,db.ForeignKey('users.username'),primary_key=True)
    first_name=db.Column(db.String)
    last_name=db.Column(db.String)
    date_of_birth=db.Column(db.String)
    gender=db.Column(db.String)
    profile_picture=db.Column(db.String)
    updation_time=db.Column(db.String,nullable=False,default=datetime.utcnow())
    user=db.relationship('User',backref='basic_profile',lazy=True,cascade='all,delete')
    def __repr__(self):
        return f"<BasicProfile {self.user_id}>"
    


class Communications(db.Model):
    __tablename__='communications'
    user_id=db.Column(db.String,db.ForeignKey('users.username'),primary_key=True)
    primary_phone_number=db.Column(db.String)
    primary_email_id=db.Column(db.String)
    secondary_phone_number=db.Column(db.String)
    secondary_email_id=db.Column(db.String)
    preferred_Mobile_of_communication=db.Column(db.String)
    preferred_email_of_communication=db.Column(db.String)
    country_code=db.Column(db.String)
    alt_country_code=db.Column(db.String)
    updation_time=db.Column(db.String,nullable=False,default=datetime.utcnow())
    user=db.relationship('User',backref='communications',lazy=True,cascade='all,delete')
    def __repr__(self):
        return f"<Communications {self.user_id}>"


class Education(db.Model):
    __tablename__='education'
    user_id=db.Column(db.String,db.ForeignKey('users.username'),primary_key=True)
    education_level=db.Column(db.String)   
    education_stream=db.Column(db.String) 
    education_institute=db.Column(db.String)
    education_start_date=db.Column(db.String)
    education_end_date=db.Column(db.String)
    education_percentage=db.Column(db.String)
    updation_time=db.Column(db.String,nullable=False,default=datetime.utcnow())
    user=db.relationship('User',backref='education',lazy=True,cascade='all,delete')
    def __repr__(self):
        return f"<Education {self.user_id}>"
    

class  SocialEngagement(db.Model):
    __tablename__='social_engagement'
    user_id=db.Column(db.String,db.ForeignKey('users.username'),primary_key=True)
    social_media_link=db.Column(db.JSON,nullable=False)
    updation_time=db.Column(db.String,nullable=False,default=datetime.utcnow())
    user=db.relationship('User',backref='social_engagement',lazy=True,cascade='all,delete')



class BasicSettings(db.Model):
    __tablename__='basic_settings'
    user_id=db.Column(db.String,db.ForeignKey('users.username'),primary_key=True)
    default_screen_mode=db.Column(db.String)
    deactivation_request=db.Column(db.String)
    deletion_request=db.Column(db.String)
    updation_time=db.Column(db.String,nullable=False,default=datetime.utcnow())
    user=db.relationship('User',backref='basic_settings',lazy=True,cascade='all,delete')
    def __repr__(self):
        return f"<BasicSettings {self.user_id}>"
    


class UserActivity(db.Model):
    __tablename__='user_activity'
    user_id=db.Column(db.String,db.ForeignKey('users.username'),primary_key=True)
    daily_reminder=db.Column(db.String)
    daily_reminder_time=db.Column(db.String)
    monthly_activity_report=db.Column(db.String)
    updation_time=db.Column(db.String,nullable=False,default=datetime.utcnow())
    user=db.relationship('User',backref='user_activity',lazy=True,cascade='all,delete')
    def __repr__(self):
        return f"<UserActivity {self.user_id}>"



class Privacy(db.Model):
    __tablename__='privacy'
    user_id=db.Column(db.String,db.ForeignKey('users.username'),primary_key=True)
    profile_visibility=db.Column(db.String)
    two_factor_authentication=db.Column(db.String)
    two_factor_authentication_method=db.Column(db.String)
    two_factor_authentication_code=db.Column(db.String)
    updation_time=db.Column(db.String,nullable=False,default=datetime.utcnow())
    user=db.relationship('User',backref='privacy',lazy=True,cascade='all,delete')
    def __repr__(self):
        return f"<Privacy {self.user_id}>"





class Admin(db.Model):
    __tablename__ = 'admin'
    admin_id = db.Column(db.String, primary_key=True)
    admin_password = db.Column(db.String, nullable=False)

    def set_admin_password(self, password):
        self.admin_password = generate_password_hash(password)
        
    def check_admin_password(self,password):
        return check_password_hash(self.admin_password,password)    





class Help(db.Model):
    __tablename__ = 'help'
    help_id = db.Column(db.String, primary_key=True)
    help_subject = db.Column(db.String)
    help_description = db.Column(db.String)
    help_needed_name = db.Column(db.String)
    help_needed_email = db.Column(db.String)
    status = db.Column(db.String, default='pending')



class Subject(db.Model):
    __tablename__ = 'subjects'
    
    subject_id = db.Column(db.String, primary_key=True)
    subject_name = db.Column(db.String, nullable=False)
    subject_description = db.Column(db.String, nullable=False)
    subject_image = db.Column(db.String, nullable=False)
    subject_level = db.Column(db.String, nullable=False)
    
    # Relationship with Chapter
    chapters = db.relationship('Chapter', backref='subject', lazy=True, cascade="all, delete")


from sqlalchemy.ext.mutable import MutableList

class Score(db.Model):
    __tablename__ = 'scores'  
    
    id = db.Column(db.Integer, primary_key=True)
    score = db.Column(db.Integer, nullable=False)
    
    user_id = db.Column(db.String, db.ForeignKey('users.username'), nullable=False)
    user = db.relationship('User', backref='scores')

    quiz_id = db.Column(db.String, db.ForeignKey('quiz.quiz_id'), nullable=False)
    quiz = db.relationship('Quiz', backref='scores')

    chapter_id = db.Column(db.String, db.ForeignKey('chapters.chapter_id'), nullable=False)
    chapter = db.relationship('Chapter', backref='scores')

    date = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)
    
    correct_answers = db.Column(db.Integer, nullable=False, default=0)
    wrong_answers = db.Column(db.Integer, nullable=False, default=0)

    def __init__(self, score, user_id, quiz_id, chapter_id, correct_answers=0, wrong_answers=0):
        self.score = score
        self.user_id = user_id
        self.quiz_id = quiz_id
        self.chapter_id = chapter_id
        self.correct_answers = correct_answers
        self.wrong_answers = wrong_answers

    def __repr__(self):
        return f"<Score {self.score} for User {self.user_id}>"
    
class Record(db.Model):
    __tablename__ = 'records' 
    quiz_id = db.Column(db.String, db.ForeignKey('quiz.quiz_id'), primary_key=True)
    user_id = db.Column(db.String, db.ForeignKey('users.username'), primary_key=True)
    record = db.Column(MutableList.as_mutable(db.JSON), default=[])
    quiz = db.relationship('Quiz', backref='records')
    user = db.relationship('User', backref='records')







# Quiz Model
class Quiz(db.Model):
    __tablename__ = 'quiz'
    
    quiz_id = db.Column(db.String, primary_key=True)
    quiz_name = db.Column(db.String, nullable=False)
    quiz_description = db.Column(db.String, nullable=True)
    date = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)
    timing = db.Column(db.Integer, nullable=False)
    premium = db.Column(db.String, nullable=True)
    status = db.Column(db.String, default='Unpublished')  # 'draft', 'published', 'archived'
    price=db.Column(db.String,default='0')
    visited=db.Column(MutableList.as_mutable(db.JSON), default=[])
    publish_date=db.Column(db.String)
    chapter_id = db.Column(db.String, db.ForeignKey('chapters.chapter_id'), nullable=False)

    
    questions = db.relationship('Question', backref='quiz', cascade="all, delete", lazy=True)

    orders = db.relationship('Order', back_populates='quiz', cascade="save-update, merge")



class Order(db.Model):
    __tablename__ = 'orders'

    order_id = db.Column(db.String, primary_key=True, unique=True)
    transaction_id = db.Column(db.String, unique=True)
    order_status = db.Column(db.String, nullable=False)
    timestamp = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)

    user_id = db.Column(db.String, db.ForeignKey('users.username'), nullable=False)
    quiz_id = db.Column(db.String, db.ForeignKey('quiz.quiz_id'))


    user = db.relationship('User', back_populates='orders')
    quiz = db.relationship('Quiz', back_populates='orders')
    is_quiz= db.Column(db.String)
    transactions = db.relationship('Transaction', back_populates='order', cascade="all, delete-orphan")






class Transaction(db.Model):
    __tablename__ = 'transactions'

    transaction_id = db.Column(db.String, primary_key=True, unique=True)
    order_id = db.Column(db.String, db.ForeignKey('orders.order_id'), nullable=False)
    amount = db.Column(db.Float, nullable=False)
    status = db.Column(db.String, nullable=False)
    payment_mode = db.Column(db.String, nullable=True)
    timestamp = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)

    # Relationships
    order = db.relationship('Order', back_populates='transactions')

    def __repr__(self):
        return f"<Transaction {self.transaction_id}>"



class Question(db.Model):
    __tablename__ = 'questions'
    
    question_id = db.Column(db.String, primary_key=True)  # Unique ID
    question_text = db.Column(db.String, nullable=False)

    option_A = db.Column(db.String)
    option_B = db.Column(db.String)
    option_C = db.Column(db.String)
    option_D = db.Column(db.String)

    correct_options = db.Column(db.String, nullable=True) 
    correct_answer=db.Column(db.String) # ✅ Store multiple correct answers as JSON

    quiz_id = db.Column(db.String, db.ForeignKey('quiz.quiz_id'), nullable=False)  # Link Question to Quiz
    question_type = db.Column(db.String, nullable=False)  # 'radio', 'checkbox', or 'text'
    question_level = db.Column(db.String)  # 'easy', 'medium', 'hard'





class Notification(db.Model):
    __tablename__ = "notifications"

    id = db.Column(db.Integer, primary_key=True)
    message = db.Column(db.String(255), nullable=False)
    
    user_id = db.Column(db.String, db.ForeignKey("users.username"), nullable=False)
    user = db.relationship("User", back_populates="notifications")

    def __init__(self, message, user_id):
        self.message = message
        self.user_id = user_id

    def __repr__(self):
        return f"<Notification {self.id}>"


class Chapter(db.Model):
    __tablename__ = 'chapters'

    chapter_id = db.Column(db.String, primary_key=True, nullable=False)
    chapter_name = db.Column(db.String)
    chapter_description = db.Column(db.String)

    subject_id = db.Column(db.String, db.ForeignKey('subjects.subject_id'), nullable=False)
    
    # Relationship with Quiz and Question
    quizzes = db.relationship('Quiz', backref='chapter', lazy=True, cascade="all, delete")
   


class Badges(db.Model):
    __tablename__='badges'
    badge_id=db.Column(db.String,primary_key=True)
    badge_name=db.Column(db.String)
    badge_description=db.Column(db.String)
    user_id=db.relationship('User',backref='badges',lazy=True,cascade='all,delete')
    user_id=db.Column(db.String,db.ForeignKey('users.username'),nullable=False)




class Points(db.Model):
    __tablename__='points'
    point_id=db.Column(db.String,primary_key=True)
    total_points=db.Column(db.String)
    user_id=db.relationship('User',backref='points',lazy=True,cascade='all,delete')
    user_id=db.Column(db.String,db.ForeignKey('users.username'),nullable=False)



class Level(db.Model):
    __tablename__='level'
    level_id=db.Column(db.String,primary_key=True)
    level_name=db.Column(db.String)
    level_description=db.Column(db.String)
    user_id=db.relationship('User',backref='level',lazy=True,cascade='all,delete')
    user_id=db.Column(db.String,db.ForeignKey('users.username'),nullable=False)