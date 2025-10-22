import os
from dotenv import load_dotenv

class Configuration:
    """
    Loads and validates SMTP/email configuration from environment variables.
    """

    def __init__(self):
        # Load environment variables from .env file (if present)
        load_dotenv()

        self.FROM = os.getenv("FROM")
        self.HOSTNAME = os.getenv("HOSTNAME")
        self.PORT = self._convert_port(os.getenv("PORT"))
        self.USER_NAME = os.getenv("USER_NAME")
        self.PASSWORD = os.getenv("PASSWORD")

        # Immediately validate configuration
        self._validate_env()

    def _convert_port(self, port_value: str) -> int:
        """Converts PORT to int safely."""
        if not port_value:
            return None
        try:
            return int(port_value)
        except ValueError:
            raise ValueError(f"Invalid PORT value: {port_value}. Must be an integer.")

    def _validate_env(self):
        """Ensures all required environment variables are set."""
        required_vars = {
            "FROM": self.FROM,
            "HOSTNAME": self.HOSTNAME,
            "PORT": self.PORT,
            "USER_NAME": self.USER_NAME,
            "PASSWORD": self.PASSWORD,
        }

        missing = [name for name, value in required_vars.items() if not value]
        if missing:
            raise ValueError(f"Missing required environment variables: {', '.join(missing)}")

    def __repr__(self):
        """Readable representation (masks password)."""
        return (
            f"Configuration(FROM='{self.FROM}', HOSTNAME='{self.HOSTNAME}', "
            f"PORT={self.PORT}, USER_NAME='{self.USER_NAME}', PASSWORD='***')"
        )
