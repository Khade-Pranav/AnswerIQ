
"""Shared fixtures for Flask integration tests."""

from unittest.mock import Mock

import pytest

import main
from src.history_manager import HistoryManager


@pytest.fixture
def isolated_history(tmp_path, monkeypatch):
    """Use temporary storage instead of real evaluation history."""

    manager = HistoryManager(
        str(tmp_path / "history.json")
    )

    monkeypatch.setattr(main, "history_mgr", manager)

    return manager


@pytest.fixture
def mock_engine(monkeypatch):
    """Prevent real AI and NLP evaluation during route tests."""

    engine = Mock()

    monkeypatch.setattr(
        main, "get_evaluator", lambda: engine
    )

    return engine


@pytest.fixture
def app_client(isolated_history, mock_engine, monkeypatch):
    """Create an isolated Flask test client."""

    monkeypatch.setitem(
        main.app.config, "TESTING", True
    )

    with main.app.test_client() as client:
        yield client


@pytest.fixture
def valid_submission():
    """Return a valid answer evaluation submission."""

    return {
        "question": "What is TCP?",
        "student_answer": "TCP is a reliable transport protocol.",
        "max_marks": "5"
    }
