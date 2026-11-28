import pytest

from src.organizer import organize_note

def test_empty_note():
    with pytest.raises(ValueError, match="não pode estar vazia"):
        organize_note("")

def test_note_with_spaces():
    with pytest.raises(ValueError, match="não pode estar vazia"):
        organize_note("   ")

def test_organize_valid_note(monkeypatch):
    """Testa o organizador sem realizar chamada real ao LLM."""

    simulated_config = {"model": "modelo-teste"}
    simulated_response = "1. Tarefa: Revisar contrato"

    def load_simulated_config():
        return simulated_config

    def call_simulated_llm(note, config):
        assert note == "Revisar contrato"
        assert config == simulated_config
        return simulated_response

    monkeypatch.setattr(
        "src.organizer.load_config",
        load_simulated_config
    )

    monkeypatch.setattr(
        "src.organizer.call_llm",
        call_simulated_llm
    )

    result = organize_note(" Revisar contrato ")

    assert result == simulated_response
