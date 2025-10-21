from flask import Blueprint, request, jsonify
from .email_utils import send_email

email_bp = Blueprint('email', __name__)

@email_bp.route('/api/send-email', methods=['POST'])
def handle_email():
    try:
        to = request.form.get('to')
        subject = request.form.get('subject')
        body = request.form.get('body')
        cc = request.form.get('cc')
        bcc = request.form.get('bcc')
        attachment = request.files.get('attachment')

        if not all([to, subject, body]):
            return jsonify({"error": "Missing required fields: 'to', 'subject', or 'body'"}), 400

        success, message = send_email(to, subject, body, cc, bcc, attachment)

        if success:
            return jsonify({"message": message}), 200
        else:
            return jsonify({"error": message}), 500

    except Exception as e:
        return jsonify({"error": f"Unexpected error: {str(e)}"}), 500
