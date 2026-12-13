
"""Tests for application health and readiness endpoints."""

from types import SimpleNamespace
from unittest.mock import Mock

import pytest

import main


@pytest.fixture
def client():
    """Create a Flask test client."""

    with main.app.test_client() as test_client:
        yield test_client


def create_mock_engine(
    dataset=True,
    retriever=True,
    semantic=True
):
    """Create a controlled evaluation engine."""

    return SimpleNamespace(
        records=[object()] if dataset else [],
        retriever=object() if retriever else None,
        semantic_matcher=object() if semantic else None,
        _init_components=Mock()
    )


class TestHealthEndpoint:

    def test_health_status_code(self, client):
        response = client.get("/health")

        assert response.status_code == 200

    def test_health_response(self, client):
        response = client.get("/health")

        assert response.get_json() == {
            "status": "healthy",
            "service": "AnswerIQ"
        }

    def test_health_content_type(self, client):
        response = client.get("/health")

        assert response.is_json

    def test_health_without_evaluator(
        self, client, monkeypatch
    ):
        mock_get = Mock(
            side_effect=RuntimeError("Engine unavailable")
        )

        monkeypatch.setattr(
            main, "get_evaluator", mock_get
        )

        response = client.get("/health")

        assert response.status_code == 200
        mock_get.assert_not_called()


class TestReadinessEndpoint:

    def test_ready_engine(self, client, monkeypatch):
        engine = create_mock_engine()

        monkeypatch.setattr(
            main, "get_evaluator", lambda: engine
        )

        response = client.get("/ready")

        assert response.status_code == 200
        assert response.get_json()["status"] == "ready"

    def test_readiness_checks(self, client, monkeypatch):
        engine = create_mock_engine()

        monkeypatch.setattr(
            main, "get_evaluator", lambda: engine
        )

        response = client.get("/ready")

        assert response.get_json()["checks"] == {
            "dataset": True,
            "retriever": True,
            "semantic_matcher": True
        }

    def test_missing_dataset(self, client, monkeypatch):
        engine = create_mock_engine(dataset=False)

        monkeypatch.setattr(
            main, "get_evaluator", lambda: engine
        )

        response = client.get("/ready")

        assert response.status_code == 503
        assert response.get_json()["status"] == "not_ready"
        assert response.get_json()["checks"]["dataset"] is False

    def test_missing_retriever(self, client, monkeypatch):
        engine = create_mock_engine(retriever=False)

        monkeypatch.setattr(
            main, "get_evaluator", lambda: engine
        )

        response = client.get("/ready")

        assert response.status_code == 503
        assert response.get_json()["checks"]["retriever"] is False

    def test_missing_semantic_matcher(
        self, client, monkeypatch
    ):
        engine = create_mock_engine(semantic=False)

        monkeypatch.setattr(
            main, "get_evaluator", lambda: engine
        )

        response = client.get("/ready")

        assert response.status_code == 503

    def test_engine_initialization_failure(
        self, client, monkeypatch
    ):
        def failing_engine():
            raise RuntimeError("Internal initialization error")

        monkeypatch.setattr(
            main, "get_evaluator", failing_engine
        )

        response = client.get("/ready")

        assert response.status_code == 503
        assert response.get_json()["status"] == "not_ready"

    def test_sensitive_error_not_exposed(
        self, client, monkeypatch
    ):
        def failing_engine():
            raise RuntimeError("mock-private-secret")

        monkeypatch.setattr(
            main, "get_evaluator", failing_engine
        )

        response = client.get("/ready")

        assert response.status_code == 503
        assert "mock-private-secret" not in (
            response.get_data(as_text=True)
        )

    def test_dataset_initialization_retry(
        self, client, monkeypatch
    ):
        engine = create_mock_engine(
            dataset=False,
            retriever=False
        )

        def recover():
            engine.records = [object()]
            engine.retriever = object()

        engine._init_components.side_effect = recover

        monkeypatch.setattr(
            main, "get_evaluator", lambda: engine
        )

        response = client.get("/ready")

        assert response.status_code == 200
        engine._init_components.assert_called_once()

    def test_ready_engine_not_reinitialized(
        self, client, monkeypatch
    ):
        engine = create_mock_engine()

        monkeypatch.setattr(
            main, "get_evaluator", lambda: engine
        )

        response = client.get("/ready")

        assert response.status_code == 200
        engine._init_components.assert_not_called()
