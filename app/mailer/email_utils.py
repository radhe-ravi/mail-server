import smtplib
from email.message import EmailMessage
from .config import MAIL_USER, MAIL_PASS, get_smtp_config

def send_email(to_email, subject, body, cc=None, bcc=None, attachment=None):
    smtp_cfg = get_smtp_config()
    msg = EmailMessage()
    msg['Subject'] = subject
    msg['From'] = MAIL_USER
    msg['To'] = to_email

    recipients = [to_email]

    if cc:
        msg['Cc'] = cc
        recipients += cc.split(',')

    if bcc:
        msg['Bcc'] = bcc
        recipients += bcc.split(',')

    msg.set_content(body)

    if attachment:
        file_data = attachment.read()
        msg.add_attachment(
            file_data,
            maintype='application',
            subtype='octet-stream',
            filename=attachment.filename
        )

    if smtp_cfg["use_ssl"]:
        with smtplib.SMTP_SSL(smtp_cfg["host"], smtp_cfg["port"]) as smtp:
            smtp.login(MAIL_USER, MAIL_PASS)
            smtp.send_message(msg)
    else:
        with smtplib.SMTP(smtp_cfg["host"], smtp_cfg["port"]) as smtp:
            smtp.ehlo()
            smtp.starttls()
            smtp.login(MAIL_USER, MAIL_PASS)
            smtp.send_message(msg)
