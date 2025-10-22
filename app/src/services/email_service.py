import smtplib
import os
from email.message import EmailMessage
from src.config.configuration import Configuration
from typing import Optional, Tuple


class EmailService:

    def __init__(
        self,
        to: str,
        cc: str,
        bcc: Optional[str],
        subject: str,
        body: str,
        attachment: Optional[object],
    ):
        self.to = to
        self.cc = cc
        self.bcc = bcc
        self.subject = subject
        self.body = body
        self.attachment = attachment

        config = Configuration()

        self.from_mail = config.FROM
        self.hostname = config.HOSTNAME
        self.port = config.PORT
        self.username = config.USER_NAME
        self.password = config.PASSWORD

    def validate_mail_data(self) -> Optional[Tuple[dict, int]]:
        """
        Validates the required email fields.

        Returns:
            If validation fails, returns a tuple of a dictionary with the error message and the HTTP status code (400).
            Otherwise, returns None indicating no validation error.
        """

        if not self.to_mail or not self.subject or not self.body:
            return {"error": "Missing required fields: 'to', 'subject', or 'body'"}, 400
        return None

    def create_message(self) -> Tuple[EmailMessage, list]:
        """
        Creates an email message, including CC, BCC, and attachments.

        Returns:
            A tuple containing the created `EmailMessage` object and the list of recipients.
        """
        message = EmailMessage()
        message["To"] = self.to
        message["From"] = self.from_mail
        message["Subject"] = self.subject
        recipients = [self.to]

        if self.bcc:
            message["Bcc"] = self.bcc
            recipients += self.bcc.split(",")

        if self.cc:
            message["Cc"] = self.cc
            recipients += self.cc.split(",")

        message.set_content(self.body)
        if self.attachment:
            __file_data = self.attachment.read()
            __file_name = self.attachment.filename
            message.add_attachment(
                __file_data,
                maintype="application",
                subtype="octet-stream",
                filename=__file_name,
            )
        return message, recipients

    def send(self, message: EmailMessage, recipients: list) -> Tuple[dict, int]:
        """
        Sends the email using SMTP.

        Args:
            msg (EmailMessage): The email message to send.
            recipients (list): List of recipients.

        Returns:
            A tuple containing a response dictionary (with success or error message) and the HTTP status code.
        """

        try:
            with smtplib.SMTP_SSL(self.hostname, self.port) as smtp:
                print(self.hostname, self.port)
                smtp.login(self.username, self.password)
                print(self.username, self.password)
                smtp.sendmail(self.from_mail, recipients, message.as_string())
                print(self.from_mail, recipients, message.as_string())
            return {"message": "Email sent successfully!"}, 200
        except Exception as e:
            return {"error": f"Failed to send email: {str(e)}"}, 500
