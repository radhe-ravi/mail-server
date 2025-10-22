from flask import Blueprint, request, jsonify
from typing import Tuple
from src.services.email_service import EmailService


class EmailBluePrint:

    def __init__(self):
        self.blueprint = Blueprint("email", __name__)
        self._register_route()

    def _register_route(self):
        self.blueprint.add_url_rule(
            "/api/v1/email/send", "send_mail", self.send_mail, methods=["POST"]
        )

    def send_mail(self) -> Tuple[dict, int]:
        try:
            data = request.form or request.get_json() or {}
            to = data.get("to")
            subject = data.get("subject")
            body = data.get("body")
            cc = data.get("cc")
            bcc = data.get("bcc")
            attachment = request.files.get("attachment")

            if not all([to, subject, body]):
                return (
                    jsonify(
                        {"error": "Missing required fields: 'to', 'subject', or 'body'"}
                    ),
                    400,
                )

            mail_service = EmailService(
                to, cc, bcc, subject=subject, body=body, attachment=attachment
            )

            mail, recipients = mail_service.create_message()
            message, success = mail_service.send(mail, recipients)
            if success:
                return jsonify({"message": message}), 200
            else:
                return jsonify({"error": message}), 500
        except Exception as e:
            return jsonify({"error": f"Unexpected error: {str(e)}"}), 500
