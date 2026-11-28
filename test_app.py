import pytest

from app import app


@pytest.fixture
def client():
    return app.test_client()


def test_questions_sans_bonne_reponse(client):
    reponse = client.get("/questions")
    assert reponse.status_code == 200
    for q in reponse.get_json():
        assert "bonne" not in q


def test_bonne_reponse(client):
    reponse = client.post("/reponse", json={"question": 0, "choix": 1})
    assert reponse.status_code == 200
    assert reponse.get_json()["correct"] is True


def test_mauvaise_reponse(client):
    reponse = client.post("/reponse", json={"question": 0, "choix": 0})
    assert reponse.get_json()["correct"] is False


@pytest.mark.parametrize(
    "corps, code",
    [
        ({"question": 9, "choix": 1}, 404),
        ({"question": "0", "choix": 1}, 404),
        ({"choix": 1}, 400),
    ],
)
def test_erreurs(client, corps, code):
    assert client.post("/reponse", json=corps).status_code == code