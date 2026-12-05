
"""Regression tests for history error handling."""

import json

import pytest

from src.history_manager import HistoryManager
from src.exceptions import (
    HistoryError,
    HistoryReadError,
    HistoryWriteError,
)


def test_valid_history_save(tmp_path):
    path = tmp_path / "history.json"
    manager = HistoryManager(str(path))

    record_id = manager.save_record({
        "question": "What is TCP?",
        "student_answer": "A transport protocol."
    })

    assert manager.get_by_id(record_id) is not None


def test_corrupted_history_raises_error(tmp_path):
    path = tmp_path / "history.json"
    manager = HistoryManager(str(path))

    path.write_text("invalid JSON", encoding="utf-8")

    with pytest.raises(HistoryReadError):
        manager.load_all()


def test_invalid_history_structure(tmp_path):
    path = tmp_path / "history.json"
    manager = HistoryManager(str(path))

    path.write_text("{}", encoding="utf-8")

    with pytest.raises(HistoryReadError):
        manager.load_all()


def test_corrupted_history_not_overwritten(tmp_path):
    path = tmp_path / "history.json"
    manager = HistoryManager(str(path))

    original_content = "corrupted history"
    path.write_text(original_content, encoding="utf-8")

    with pytest.raises(HistoryReadError):
        manager.save_record({"question": "What is TCP?"})

    assert path.read_text(encoding="utf-8") == original_content


def test_history_write_failure(tmp_path, monkeypatch):
    path = tmp_path / "history.json"
    manager = HistoryManager(str(path))

    def fail_write(*args, **kwargs):
        raise OSError("Simulated storage failure")

    monkeypatch.setattr("builtins.open", fail_write)

    with pytest.raises(HistoryWriteError):
        manager._write_records([])


def test_serialization_failure_preserves_history(tmp_path):
    path = tmp_path / "history.json"
    manager = HistoryManager(str(path))

    original_content = path.read_text(encoding="utf-8")

    with pytest.raises(HistoryWriteError):
        manager.save_record({"invalid": object()})

    assert path.read_text(encoding="utf-8") == original_content


def test_clear_history(tmp_path):
    path = tmp_path / "history.json"
    manager = HistoryManager(str(path))

    manager.save_record({"question": "What is TCP?"})

    assert manager.clear_all() is True
    assert json.loads(path.read_text(encoding="utf-8")) == []


def test_exception_inheritance():
    assert issubclass(HistoryReadError, HistoryError)
    assert issubclass(HistoryWriteError, HistoryError)
