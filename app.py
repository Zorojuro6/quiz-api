import json
from pathlib import Path

from flask import Flask, jsonify, request
from flask_cors import CORS

app = Flask(__name__)
CORS(
    app,
    origins=[
        "http://127.0.0.1:5500",
        "http://localhost:5500",
        "https://zorojuro6.github.io",
    ],
)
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
    publiques = []
    for q in charger_questions():
        publiques.append({"texte": q["texte"], "choix": q["choix"]})
    return jsonify(publiques)

@app.route("/reponse", methods=["POST"])
def reponse():
    donnees = request.get_json(silent=True)
    if donnees is None or "question" not in donnees or "choix" not in donnees:
        return jsonify({"erreur": "corps JSON invalide"}), 400
    toutes = charger_questions()
    numero = donnees["question"]
    if not isinstance(numero, int) or not 0 <= numero < len(toutes):
        return jsonify({"erreur": "question inconnue"}), 404
    bonne = toutes[numero]["bonne"]
    return jsonify({"correct": donnees["choix"] == bonne, "bonne": bonne}) 