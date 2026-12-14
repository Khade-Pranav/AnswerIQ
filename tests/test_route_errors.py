
"""Regression tests for Flask route error classification."""

from src.exceptions import HistoryWriteError


def test_evaluation_history_write_failure(
    app_client,
    mock_engine,
    isolated_history,
    valid_submission,
    sample_result,
    monkeypatch
):
    mock_engine.evaluate.return_value = sample_result

    def fail_save(result):
        raise HistoryWriteError("mock-private-storage-path")

    monkeypatch.setattr(
        isolated_history, "save_record", fail_save
    )

    response = app_client.post(
        "/evaluate", data=valid_submission
    )

    assert response.status_code == 500
    assert b"History Storage Error" in response.data
    assert b"Evaluation Processing Error" not in response.data
    assert b"mock-private-storage-path" not in response.data

    assert isolated_history.load_all() == []


def test_corrupted_history_response(
    app_client,
    isolated_history,
    mock_engine,
    valid_submission
):
    from pathlib import Path

    path = Path(isolated_history.file_path)

    path.write_text(
        "invalid history JSON",
        encoding="utf-8"
    )

    response = app_client.post(
        "/evaluate", data=valid_submission
    )

    assert response.status_code == 500
    assert b"History Storage Error" in response.data

    mock_engine.evaluate.assert_not_called()

    assert path.read_text(
        encoding="utf-8"
    ) == "invalid history JSON"
