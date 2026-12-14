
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

@pytest.fixture
def sample_result():
    """Return a realistic evaluation result for template rendering."""

    return {
        "question": "What is TCP?",
        "student_answer": "TCP is a reliable transport protocol.",
        "max_marks": 5.0,
        "awarded_marks": 4.0,
        "percentage_score": 80.0,
        "status": "sufficient_evidence",
        "status_message": "Sufficient dataset evidence.",
        "scoring_note": "Estimated evaluation score.",
        "concept_scores": [
            {
                "concept": "Reliable data transmission",
                "semantic_score": 0.8,
                "matched_keywords": ["TCP", "reliable"],
                "missing_keywords": ["acknowledgement"],
                "status": "Partial",
                "awarded_marks": 4.0,
                "max_marks": 5.0,
                "explanation": "Core concept identified.",
                "evidence_snippet": "reliable transport protocol"
            }
        ],
        "strengths": ["Identified reliable transmission."],
        "missing_concepts": ["Acknowledgement mechanism."],
        "potential_errors": [],
        "recommendations": ["Explain connection establishment."],
        "reference_answer": "TCP provides reliable data transmission.",
        "improved_answer": "TCP is a reliable connection-oriented protocol.",
        "source_files": ["test.parquet"],
        "retrieval_info": {
            "searched_records_count": 10,
            "best_similarity": 0.85,
            "threshold": 0.25,
            "top_sources": [
                {
                    "source_id": "test.parquet:row-0",
                    "file": "test.parquet",
                    "row": 0,
                    "similarity": 0.85
                }
            ]
        }
    }

