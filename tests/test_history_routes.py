
"""Integration tests for evaluation history routes."""

from src.exceptions import HistoryWriteError


def test_home_page(app_client):
    response = app_client.get("/")

    assert response.status_code == 200
    assert b"evaluationForm" in response.data


def test_empty_history(app_client):
    response = app_client.get("/?tab=history")

    assert response.status_code == 200
    assert b"No Evaluations Recorded Yet" in response.data


def test_history_listing(
    app_client, isolated_history, sample_result
):
    record_id = isolated_history.save_record(sample_result)

    response = app_client.get("/?tab=history")

    assert response.status_code == 200
    assert b"What is TCP?" in response.data
    assert record_id.encode() in response.data


def test_view_history_record(
    app_client, isolated_history, sample_result
):
    record_id = isolated_history.save_record(sample_result)

    response = app_client.get(f"/history/{record_id}")

    assert response.status_code == 200
    assert b"Viewing historical evaluation" in response.data
    assert b"80.0%" in response.data


def test_missing_history_record(app_client):
    response = app_client.get("/history/nonexistent")

    assert response.status_code == 404
    assert b"Evaluation Record Not Found" in response.data


def test_clear_history(
    app_client, isolated_history, sample_result
):
    isolated_history.save_record(sample_result)

    response = app_client.post(
        "/history/clear",
        follow_redirects=True
    )

    assert response.status_code == 200
    assert b"No Evaluations Recorded Yet" in response.data
    assert isolated_history.load_all() == []


def test_clear_history_storage_failure(
    app_client, isolated_history, monkeypatch
):
    def fail_clear():
        raise HistoryWriteError("mock-private-storage-path")

    monkeypatch.setattr(
        isolated_history, "clear_all", fail_clear
    )

    response = app_client.post("/history/clear")

    assert response.status_code == 500
    assert b"History Storage Error" in response.data
    assert b"mock-private-storage-path" not in response.data
