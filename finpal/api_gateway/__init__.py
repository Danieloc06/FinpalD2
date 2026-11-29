from pathlib import Path
from flask import Flask, jsonify, request, send_from_directory
from ..bootstrap import build_system

_STATIC = Path(__file__).resolve().parent.parent / "presentation" # creates a path to the presentation directory


def create_app(system=None):
    app = Flask(__name__) # creates a Flask application instance
    s = system or build_system()

    @app.get("/")
    def index():
        return send_from_directory(_STATIC, "index.html") # sends index file to browser

    @app.post("/api/chat") # connects frontend chatbot to Finpal's AI backend
    def chat():
        b = request.get_json(silent=True) or {}
        return jsonify(s.orchestrator.handle(b.get("user_id"), b.get("question")).to_dict())

    @app.get("/api/dictionary") # allows users to search through the Finpal Investment Dictionary
    def dictionary():
        return jsonify(entries=s.dictionary.search(request.args.get("q", "")))

    @app.get("/api/dictionary/<term>") # calls the dictionary search method
    def define(term):
        e = s.dictionary.lookup(term)
        return (jsonify(found=True, entry=e), 200) if e else (jsonify(found=False, message="Term not found."), 404)

    @app.get("/api/users")
    def users():
        return jsonify(s.users.list_public())

    return app