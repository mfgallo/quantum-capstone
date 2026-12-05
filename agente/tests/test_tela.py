"""A tela precisa abrir e chamar a rota certa."""

from fastapi.testclient import TestClient

import app


def test_tela():
    resposta = TestClient(app.app).get("/tela")
    assert resposta.status_code == 200
    assert resposta.headers["content-type"].startswith("text/html")
    assert 'fetch("/chamado"' in resposta.text
