
"""Unit tests for centralized application configuration."""

import pytest

from src.config import Config, ConfigurationError


class TestFlaskConfiguration:

    def test_default_port(self, monkeypatch):
        monkeypatch.delenv("FLASK_PORT", raising=False)
        assert Config.flask_port() == 5000

    def test_custom_port(self, monkeypatch):
        monkeypatch.setenv("FLASK_PORT", "8080")
        assert Config.flask_port() == 8080

    @pytest.mark.parametrize(
        "value", ["abc", "0", "-1", "65536", "3.5"]
    )
    def test_invalid_port(self, monkeypatch, value):
        monkeypatch.setenv("FLASK_PORT", value)

        with pytest.raises(ConfigurationError):
            Config.flask_port()

    def test_default_host(self, monkeypatch):
        monkeypatch.delenv("FLASK_HOST", raising=False)
        assert Config.flask_host() == "127.0.0.1"

    def test_custom_host(self, monkeypatch):
        monkeypatch.setenv("FLASK_HOST", "0.0.0.0")
        assert Config.flask_host() == "0.0.0.0"


class TestRetrievalConfiguration:

    def test_default_threshold(self, monkeypatch):
        monkeypatch.delenv(
            "RETRIEVAL_MIN_SIMILARITY", raising=False
        )
        assert Config.retrieval_min_similarity() == 0.25

    def test_custom_threshold(self, monkeypatch):
        monkeypatch.setenv(
            "RETRIEVAL_MIN_SIMILARITY", "0.35"
        )
        assert Config.retrieval_min_similarity() == 0.35

    @pytest.mark.parametrize(
        "value",
        ["abc", "-0.1", "0.5", "1.1", "nan", "inf", "-inf"]
    )
    def test_invalid_threshold(self, monkeypatch, value):
        monkeypatch.setenv(
            "RETRIEVAL_MIN_SIMILARITY", value
        )

        with pytest.raises(ConfigurationError):
            Config.retrieval_min_similarity()

    def test_default_top_k(self, monkeypatch):
        monkeypatch.delenv(
            "MAX_RETRIEVAL_RESULTS", raising=False
        )
        assert Config.max_retrieval_results() == 4

    def test_custom_top_k(self, monkeypatch):
        monkeypatch.setenv("MAX_RETRIEVAL_RESULTS", "8")
        assert Config.max_retrieval_results() == 8

    @pytest.mark.parametrize(
        "value", ["abc", "0", "-5", "101"]
    )
    def test_invalid_top_k(self, monkeypatch, value):
        monkeypatch.setenv(
            "MAX_RETRIEVAL_RESULTS", value
        )

        with pytest.raises(ConfigurationError):
            Config.max_retrieval_results()


class TestAIConfiguration:

    def test_missing_api_key(self, monkeypatch):
        monkeypatch.delenv(
            "GEMINI_API_KEY", raising=False
        )
        assert Config.gemini_api_key() == ""

    def test_custom_api_key(self, monkeypatch):
        monkeypatch.setenv(
            "GEMINI_API_KEY", "mock-test-key"
        )
        assert Config.gemini_api_key() == "mock-test-key"

    def test_default_ai_model(self, monkeypatch):
        monkeypatch.delenv(
            "GEMINI_MODEL", raising=False
        )
        assert Config.gemini_model() == "gemini-2.5-flash"

    def test_default_semantic_model(self, monkeypatch):
        monkeypatch.delenv(
            "SEMANTIC_SIMILARITY_MODEL", raising=False
        )
        assert Config.semantic_model() == (
            "sentence-transformers/all-MiniLM-L6-v2"
        )

    def test_custom_semantic_model(self, monkeypatch):
        monkeypatch.setenv(
            "SEMANTIC_SIMILARITY_MODEL", "test-model"
        )
        assert Config.semantic_model() == "test-model"


class TestLoggingConfiguration:

    def test_default_log_level(self, monkeypatch):
        monkeypatch.delenv("LOG_LEVEL", raising=False)
        assert Config.log_level() == "INFO"

    @pytest.mark.parametrize(
        "value, expected",
        [
            ("debug", "DEBUG"),
            ("warning", "WARNING"),
            ("ERROR", "ERROR"),
            ("invalid", "INFO")
        ]
    )
    def test_log_levels(
        self, monkeypatch, value, expected
    ):
        monkeypatch.setenv("LOG_LEVEL", value)
        assert Config.log_level() == expected
