from flask import Flask
from src.config.configuration import Configuration
from src.routes.routes import EmailBluePrint
def email_app():
    application = Flask(__name__)

    _blue_print=EmailBluePrint()
    application.register_blueprint(_blue_print.blueprint)
    return application


if __name__ == "__main__":
   application = email_app()
   application.run(host="0.0.0.0", port=5010, debug=True)