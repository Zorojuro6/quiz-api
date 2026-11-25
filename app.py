import json
from pathlib import Path

from flask import Flask, jsonify

app = Flask(__name__)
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