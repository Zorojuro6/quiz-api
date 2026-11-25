import json
from pathlib import Path

from flask import Flask, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app, origins=["http://127.0.0.1:5500", "http://localhost:5500"])
DOSSIER = Path(__file__).parent

def charger_questions():
    with open(DOSSIER/"questions.json", encoding="utf-8") as f:
        return json.load(f)

@app.route("/")
def acceuil():
    return "API du quiz"

@app.route("/sante")
def sante():
    return jsonify({"status": "ok"})

@app.route("/questions")
def questions():
    return jsonify(charger_questions())