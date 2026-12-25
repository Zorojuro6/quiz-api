[Français](README.fr.md) | English

# Quiz API

A small Python (Flask) API that serves the questions of a quiz and checks the answers. The server is the only one that knows the correct answers: they are only revealed after the player has answered.

It is used by the [quiz](https://github.com/Zorojuro6/quiz) ([live demo](https://zorojuro6.github.io/quiz/), interface in French).

## Features

- `GET /questions`: the list of questions, **without** the correct answer
- `POST /reponse`: checks an answer and returns the correct one
- `GET /sante`: health check (is the server running?)
- Request body validation, with HTTP status codes 400 and 404
- CORS restricted to the quiz: the local one (`127.0.0.1:5500` and `localhost:5500`) and the published site
- Automated tests with pytest

The routes and the JSON field names are in French (`reponse`, `sante`, `texte`, `choix`, `bonne`) because the project was written in French.

## Installation

Python 3 is required. On Windows (Git Bash):

```
git clone https://github.com/Zorojuro6/quiz-api.git
cd quiz-api
py -m venv .venv
source .venv/Scripts/activate
py -m pip install -r requirements.txt
```

## Usage

Start the server, with `(.venv)` active in the prompt:

```
py -m flask --app app run --debug
```

The API listens on `http://127.0.0.1:5000`. Stop it with `Ctrl+C`.

### Routes

| Method | Path | Request body | Response |
|---|---|---|---|
| GET | `/` | none | the text "API du quiz" |
| GET | `/sante` | none | `{"status": "ok"}` |
| GET | `/questions` | none | a list of `{"texte", "choix"}` |
| POST | `/reponse` | `{"question": 0, "choix": 1}` | `{"correct": true, "bonne": 1}` |

`question` is the position of the question in the list (starting at 0), and `choix` is the position of the chosen answer.

Error codes of `POST /reponse`:

- `400`: missing or invalid body (not valid JSON, or `question` or `choix` is missing)
- `404`: unknown question number, or a number that is not an integer
- `405`: method not allowed (a GET on this path, for example)

### Example

```
curl -i -X POST http://127.0.0.1:5000/reponse -H "Content-Type: application/json" -d '{"question": 0, "choix": 1}'
```

## Tests

```
py -m pytest
```

The tests use Flask's test client: there is no need to start the server.

## Deployment

The API is hosted on Render (free plan): https://quiz-api-zmqj.onrender.com/

Service settings:

- Build command: `pip install -r requirements.txt`
- Start command: `gunicorn app:app`

`gunicorn` does not run on Windows: locally, use `flask run` (see Usage).

CORS allows the local quiz (port 5500) and the published site `https://zorojuro6.github.io`.

## Project structure

```
quiz-api/
├── app.py             # the Flask application and its routes
├── questions.json     # the questions and their correct answers
├── test_app.py        # the pytest tests
└── requirements.txt   # the packages to install
```

Format of `questions.json`: each question has a `texte`, a list of `choix`, and `bonne`, the position of the correct answer (starting at 0).

## Known limitations

- On Render, the API runs with gunicorn; `flask run` is only for local use
- On the free plan, the service goes to sleep after a period of inactivity, so the first request can take about a minute
- The questions are read from the file on every request, and the question numbers depend on their order: changing the order in `questions.json` changes the numbers
- The tests assume that the correct answer to the first question is position 1: editing `questions.json` can make them fail
- No authentication and no rate limiting
- Tested on Windows only

## Possible improvements

- Store the questions in a database
- Add a score per player
