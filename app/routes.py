from flask import Blueprint, request, jsonify
import os
import smtplib
from email.message import EmailMessage

email_bp = Blueprint('email', __name__)

@email_bp.route('/api/send-email', methods=['POST'])
def send_email():
    try:
        # Required fields
        to_email = request.form.get('to')
        subject = request.form.get('subject')
        body = request.form.get('body')

        # Optional fields
        cc_mail = request.form.get('cc')
        bcc_mail = request.form.get('bcc')
        attachment = request.files.get('attachment')

        # Validate required fields
        if not all([to_email, subject, body]):
            return jsonify({"error": "Missing one or more required fields: 'to', 'subject', 'body'"}), 400

        # Create the email
        msg = EmailMessage()
        msg['Subject'] = subject
        msg['From'] = os.environ.get('GMAIL_USER')
        msg['To'] = to_email

        if cc_mail:
            msg['Cc'] = cc_mail
        if bcc_mail:
            msg['Bcc'] = bcc_mail

        msg.set_content(body)

        # Add attachment if present
        if attachment:
            file_data = attachment.read()
            file_name = attachment.filename
            msg.add_attachment(file_data, maintype='application', subtype='octet-stream', filename=file_name)

        # with smtplib.SMTP_SSL('smtp.office365.com', 587) as smtp:
        #     smtp.login(os.environ.get('GMAIL_USER'), os.environ.get('GMAIL_PASS'))
        #     smtp.send_message(msg)

        with smtplib.SMTP("smtp.office365.com", 587) as smtp:
                    smtp.ehlo()
                    smtp.starttls()  # Correct for port 587
                    smtp.login(os.environ["GMAIL_USER"], os.environ["GMAIL_PASS"])
                    smtp.send_message(msg)

        return jsonify({"message": "Email sent successfully"}), 200

    except Exception as e:
        return jsonify({"error": f"Failed to send email: {str(e)}"}), 500