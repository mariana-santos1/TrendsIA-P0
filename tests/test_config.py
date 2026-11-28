import pytest

from src.config import load_config

@pytest.fixture
def valid_config(monkeypatch):
    """Define configurações simuladas para os testes."""

    variables = {
        "LLM_API_BASE_URL": "https://exemplo.com/v1",
        "LLM_API_PATH": "/chat/completions",
        "LLM_API_KEY": "chave_simulada",
        "LLM_MODEL": "modelo-teste",
        "LLM_MAX_TOKENS": "2048",
        "LLM_TIMEOUT": "60"
    }

    for name, value in variables.items():
        monkeypatch.setenv(name, value)

def test_load_valid_config(valid_config):
    config = load_config()

    assert config["model"] == "modelo-teste"
    assert config["max_tokens"] == 2048
    assert config["timeout"] == 60.0

def test_missing_credential(monkeypatch, valid_config):
    monkeypatch.setenv("LLM_API_KEY", "")

    with pytest.raises(ValueError, match="chave da API"):
        load_config()

def test_missing_url(monkeypatch, valid_config):
    monkeypatch.setenv("LLM_API_BASE_URL", "")

    with pytest.raises(ValueError, match="URL da API"):
        load_config()

def test_invalid_max_tokens(monkeypatch, valid_config):
    monkeypatch.setenv("LLM_MAX_TOKENS", "abc")

    with pytest.raises(ValueError, match="parâmetros numéricos"):
        load_config()

def test_negative_timeout(monkeypatch, valid_config):
    monkeypatch.setenv("LLM_TIMEOUT", "-60")

    with pytest.raises(ValueError, match="timeout"):
        load_config()
