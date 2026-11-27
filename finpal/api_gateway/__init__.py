from pathlib import Path
from flask import Flask, send_from_directory

_STATIC = Path(__file__).resolve().parent.parent / "presentation" # creates a path to the presentation directory


def create_app():
    app = Flask(__name__) # creates a Flask application instance

    @app.get("/")
    def index():
        return send_from_directory(_STATIC, "index.html") # sends index file to browser
    return app