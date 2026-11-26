from dotenv import load_dotenv
from flask_cors import CORS
from flask import Flask
import os

from controller.chat_controller import chat_bp

load_dotenv()

app = Flask(__name__)
app.register_blueprint(chat_bp)

app.secret_key = os.environ.get("FLASK_SECRET_KEY")
CORS(app, supports_credentials=True)   

if __name__ == "__main__":
    app.run(debug=True)