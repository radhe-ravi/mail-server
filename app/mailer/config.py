import os
from dotenv import load_dotenv

load_dotenv()

MAIL_USER = os.getenv("MAIL_USER")
MAIL_PASS = os.getenv("MAIL_PASS")
MAIL_PROVIDER = os.getenv("MAIL_PROVIDER", "gmail").lower()

SMTP_CONFIGS = {
    "gmail": {
        "host": "smtp.gmail.com",
        "port": 465,
        "use_ssl": True
    },
    "outlook": {
        "host": "smtp.office365.com",
        "port": 587,
        "use_ssl": False  # Use TLS
    }
}

def get_smtp_config():
    return SMTP_CONFIGS.get(MAIL_PROVIDER, SMTP_CONFIGS["gmail"])
