
import os
import uuid
import base64
import imghdr
import re
from flask import current_app
from flask_mail import Message

from .extensions import mail

def send_otp(email, otp):
    """Sends an OTP email to the specified user."""
    msg = Message('Your OTP Verification Code', recipients=[email])
    msg.body = (
        f'Your verification code is: {otp}. \n'
        'Please enter this code on the website to confirm your identity. '
        'This code will expire in 10 minutes. For security, never share this code with anyone.'
    )
    # The 'mail' object is imported, so this works
    mail.send(msg)

def send_html_email(subject, recipients, html_body):
    """Sends an HTML email to the specified recipients."""
    msg = Message(subject, recipients=recipients)
    msg.html = html_body
    # Also set a plain text fallback for better email client compatibility
    msg.body = "This email contains HTML content. Please view it in an HTML-compatible email client."
    mail.send(msg)

def send_text_email(subject, recipients, text_body):
    """Sends a plain text email to the specified recipients."""
    msg = Message(subject, recipients=recipients)
    msg.body = text_body
    mail.send(msg)

def send_email_reminder(recipient_email, subject, body, is_html=True):
    """
    Sends an email reminder.

    Args:
        recipient_email (str): The email address of the recipient.
        subject (str): The subject line of the email.
        body (str): The content of the email (can be plain text or HTML).
        is_html (bool): Set to True if the body contains HTML content, False otherwise.
    """
    try:
        # Default to HTML email for reminders
        if is_html:
            send_html_email(subject, [recipient_email], body)
        else:
            send_text_email(subject, [recipient_email], body)
        print(f"Email reminder sent successfully to {recipient_email}")
    except Exception as e:
        print(f"Failed to send email reminder to {recipient_email}: {e}")

def save_base64_image(base64_string):
    """
    Decodes a Base64 string, saves it as an image to the uploads folder,
    and returns the unique filename.
    """
    if not base64_string:
        return None, "No image data provided"

    try:
        # 1. Clean the base64 string
        base64_string = re.sub(r'^data:image/\w+;base64,', '', base64_string)

        # 2. Add correct padding if missing
        missing_padding = len(base64_string) % 4
        if missing_padding:
            base64_string += "=" * (4 - missing_padding)

        # 3. Decode the string
        image_data = base64.b64decode(base64_string)

        # 4. Detect image format and validate
        file_extension = imghdr.what(None, image_data)
        if file_extension not in current_app.config['ALLOWED_EXTENSIONS']:
            return None, "Invalid or disallowed image format"
        
        # Normalize jpeg to jpg
        file_extension = "jpg" if file_extension == "jpeg" else file_extension

        # 5. Generate a secure, unique filename
        new_filename = f"{uuid.uuid4()}.{file_extension}"
        upload_folder = current_app.config['UPLOAD_FOLDER']

        # Ensure the upload directory exists
        os.makedirs(upload_folder, exist_ok=True)

        # 6. Save the file
        file_path = os.path.join(upload_folder, new_filename)
        with open(file_path, "wb") as image_file:
            image_file.write(image_data)

        return new_filename, None  # Success
        
    except (base64.binascii.Error, Exception) as e:
        # Log the error for debugging
        current_app.logger.error(f"Error saving base64 image: {e}")
        return None, f"An error occurred while saving the image."