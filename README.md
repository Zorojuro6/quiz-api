# API du quiz

Petite API en Python (Flask) qui fournit les questions d'un quiz et corrige les réponses. Le serveur est le seul à connaître les bonnes réponses : elles ne sont révélées qu'après que le joueur a répondu.

Elle est utilisée par le [quiz](https://github.com/Zorojuro6/quiz) (branche `api-locale`).

## Fonctionnalités

- `GET /questions` : la liste des questions, **sans** la bonne réponse
- `POST /reponse` : corrige une réponse et renvoie la bonne
- `GET /sante` : vérifie que le serveur tourne
- Validation du corps de la requête, avec les codes HTTP 400 et 404
- CORS limité au quiz local (`127.0.0.1:5500` et `localhost:5500`)
- Tests automatiques avec pytest

## Installation

Python 3 est nécessaire. Sous Windows (Git Bash) :

```
git clone https://github.com/Zorojuro6/quiz-api.git
cd quiz-api
py -m venv .venv
source .venv/Scripts/activate
py -m pip install -r requirements.txt
```

## Utilisation

Lancer le serveur, avec `(.venv)` actif dans l'invite :

```
py -m flask --app app run --debug
```

L'API répond sur `http://127.0.0.1:5000`. Arrêt avec `Ctrl+C`.

### Routes

| Méthode | Adresse | Corps de la requête | Réponse |
|---|---|---|---|
| GET | `/` | aucun | texte « API du quiz » |
| GET | `/sante` | aucun | `{"status": "ok"}` |
| GET | `/questions` | aucun | liste de `{"texte", "choix"}` |
| POST | `/reponse` | `{"question": 0, "choix": 1}` | `{"correct": true, "bonne": 1}` |

`question` est la position de la question dans la liste (à partir de 0), `choix` la position de la réponse choisie.

Codes d'erreur de `POST /reponse` :

- `400` : corps absent ou invalide (ce n'est pas du JSON, ou il manque `question` ou `choix`)
- `404` : numéro de question inconnu, ou qui n'est pas un nombre entier
- `405` : méthode non autorisée (un GET sur cette adresse, par exemple)

### Exemple

```
curl -i -X POST http://127.0.0.1:5000/reponse -H "Content-Type: application/json" -d '{"question": 0, "choix": 1}'
```

## Tests

```
py -m pytest
```

Les tests utilisent le client de test de Flask : il n'est pas nécessaire de lancer le serveur.

## Déploiement

L'API est hébergée sur Render (offre gratuite) : https://quiz-api-zmqj.onrender.com/

Réglages du service :

- Build Command : `pip install -r requirements.txt`
- Start Command : `gunicorn app:app`

`gunicorn` ne fonctionne pas sous Windows : en local, on utilise `flask run` (voir Utilisation).

Le CORS autorise le quiz local (ports 5500) et le site publié `https://zorojuro6.github.io`.

## Structure

```
quiz-api/
├── app.py             # l'application Flask et ses routes
├── questions.json     # les questions et leurs bonnes réponses
├── test_app.py        # les tests pytest
└── requirements.txt   # les paquets à installer
```

Format de `questions.json` : chaque question a un `texte`, une liste de `choix` et `bonne`, la position de la bonne réponse (à partir de 0).

## Limites connues

- Serveur de développement uniquement : il n'est pas prévu pour un usage réel sur Internet
- L'API n'est pas en ligne : elle ne tourne que sur l'ordinateur local
- Le CORS n'autorise que le quiz lancé en local (ports 5500) : une autre adresse sera refusée par le navigateur
- Les questions sont lues dans le fichier à chaque requête, et les numéros dépendent de leur ordre : changer l'ordre dans `questions.json` change les numéros
- Les tests supposent que la bonne réponse de la première question est la position 1 : modifier `questions.json` peut les faire échouer
- Pas d'authentification, et pas de limite du nombre de requêtes
- Testé uniquement sous Windows

## Améliorations possibles

- Mettre l'API en ligne et l'utiliser avec le quiz publié
- Stocker les questions dans une base de données
- Ajouter un score par joueur
