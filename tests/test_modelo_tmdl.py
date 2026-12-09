"""Testes de integridade do modelo semântico TMDL."""

from scripts.validar_modelo_tmdl import validate_model


def test_semantic_model_tmdl_has_no_errors() -> None:
    assert validate_model() == []
