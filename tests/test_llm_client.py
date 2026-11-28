import pytest
import requests

from src.llm_client import call_llm

@pytest.fixture
def config():
    return {
        "base_url": "https://exemplo.com/v1",
        "path": "/chat/completions",
        "api_key": "chave_simulada",
        "model": "modelo-teste",
        "max_tokens": 2048,
        "timeout": 60
    }

def simulate_response(status_code, data=None):
    """Cria uma resposta HTTP simulada."""

    response = requests.Response()
    response.status_code = status_code
    response._content = b""

    if data is not None:
        import json
        response._content = json.dumps(data).encode("utf-8")
        response.headers["Content-Type"] = "application/json"

    return response

def test_invalid_credential(monkeypatch, config):
    monkeypatch.setattr(
        "src.llm_client.requests.post",
        lambda *args, **kwargs: simulate_response(401)
    )

    with pytest.raises(RuntimeError, match="Credencial inválida"):
        call_llm("Organizar tarefas", config)

def test_unauthorized_access(monkeypatch, config):
    monkeypatch.setattr(
        "src.llm_client.requests.post",
        lambda *args, **kwargs: simulate_response(403)
    )

    with pytest.raises(RuntimeError, match="Acesso não autorizado"):
        call_llm("Organizar tarefas", config)

def test_model_unavailable(monkeypatch, config):
    monkeypatch.setattr(
        "src.llm_client.requests.post",
        lambda *args, **kwargs: simulate_response(503)
    )

    with pytest.raises(RuntimeError, match="sobrecarregado"):
        call_llm("Organizar tarefas", config)

def test_request_limit(monkeypatch, config):
    monkeypatch.setattr(
        "src.llm_client.requests.post",
        lambda *args, **kwargs: simulate_response(429)
    )

    with pytest.raises(RuntimeError, match="Limite de solicitações"):
        call_llm("Organizar tarefas", config)

def test_timeout(monkeypatch, config):
    def simulate_timeout(*args, **kwargs):
        raise requests.exceptions.Timeout()

    monkeypatch.setattr(
        "src.llm_client.requests.post",
        simulate_timeout
    )

    with pytest.raises(RuntimeError, match="tempo limite"):
        call_llm("Organizar tarefas", config)

def test_connection_failure(monkeypatch, config):
    def simulate_connection(*args, **kwargs):
        raise requests.exceptions.ConnectionError()

    monkeypatch.setattr(
        "src.llm_client.requests.post",
        simulate_connection
    )

    with pytest.raises(RuntimeError, match="conexão"):
        call_llm("Organizar tarefas", config)

def test_empty_response(monkeypatch, config):
    data = {
        "choices": [
            {
                "message": {
                    "content": "   "
                }
            }
        ]
    }

    monkeypatch.setattr(
        "src.llm_client.requests.post",
        lambda *args, **kwargs: simulate_response(200, data)
    )

    with pytest.raises(RuntimeError, match="vazia ou inválida"):
        call_llm("Organizar tarefas", config)

def test_response_in_unexpected_format(monkeypatch, config):
    data = {"resultado": "texto"}

    monkeypatch.setattr(
        "src.llm_client.requests.post",
        lambda *args, **kwargs: simulate_response(200, data)
    )

    with pytest.raises(RuntimeError, match="formato inesperado"):
        call_llm("Organizar tarefas", config)

def test_valid_response(monkeypatch, config):
    data = {
        "choices": [
            {
                "message": {
                    "content": "1. Tarefa: Revisar contrato"
                }
            }
        ]
    }

    monkeypatch.setattr(
        "src.llm_client.requests.post",
        lambda *args, **kwargs: simulate_response(200, data)
    )

    result = call_llm("Organizar tarefas", config)

    assert result == "1. Tarefa: Revisar contrato"