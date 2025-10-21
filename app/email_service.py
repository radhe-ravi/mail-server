from flask import Flask, request, jsonify
import smtplib
from email.message import EmailMessage
import os

app = Flask(__name__)

@app.route('/api/send-email', methods=['POST'])
def send_email():
    to_email = request.form.get('to')
    cc_mail = request.form.get('cc')
    bcc_mail = request.form.get('bcc')
    subject = request.form.get('subject')
    body = request.form.get('body')
    attachment = request.files.get('attachment')

    if not to_email or not subject or not body:
        return jsonify({"error": "Missing required fields: 'to', 'subject', or 'body'"}), 400

    try:
        msg = EmailMessage()
        msg['Subject'] = subject
        msg['From'] = os.environ.get('GMAIL_USER')
        msg['To'] = to_email

        recipients = [to_email]

        if cc_mail:
            msg['Cc'] = cc_mail
            recipients += cc_mail.split(',')

        if bcc_mail:
            msg['Bcc'] = bcc_mail
            recipients += bcc_mail.split(',')

        msg.set_content(body)

        if attachment:
            file_data = attachment.read()
            file_name = attachment.filename
            msg.add_attachment(
                file_data,
                maintype='application',
                subtype='octet-stream',
                filename=file_name
            )

        with smtplib.SMTP_SSL('smtp.gmail.com', 465) as smtp:
            smtp.login(os.environ.get('GMAIL_USER'), os.environ.get('GMAIL_PASS'))
            smtp.sendmail(msg['From'], recipients, msg.as_string())

        return jsonify({"message": "Email sent successfully!"}), 200

    except Exception as e:
        return jsonify({"error": f" Failed to send email: {str(e)}"}), 500
