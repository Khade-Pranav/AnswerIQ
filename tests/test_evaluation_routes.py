
"""Integration tests for the answer evaluation workflow."""

from src.dataset_loader import DatasetLoaderError


def test_successful_evaluation(
    app_client, mock_engine,
    valid_submission, sample_result
):
    mock_engine.evaluate.return_value = sample_result

    response = app_client.post(
        "/evaluate", data=valid_submission
    )

    assert response.status_code == 200
    assert b"80.0%" in response.data
    assert b"Concept-Wise Rubric Breakdown" in response.data

    mock_engine.evaluate.assert_called_once_with(
        question=valid_submission["question"],
        student_answer=valid_submission["student_answer"],
        max_marks=5.0
    )


def test_submission_normalization(
    app_client, mock_engine,
    valid_submission, sample_result
):
    mock_engine.evaluate.return_value = sample_result

    valid_submission["question"] = "  What is TCP?  "
    valid_submission["student_answer"] = (
        "  TCP is a reliable transport protocol.  "
    )
    valid_submission["max_marks"] = " 5 "

    response = app_client.post(
        "/evaluate", data=valid_submission
    )

    assert response.status_code == 200

    mock_engine.evaluate.assert_called_once_with(
        question="What is TCP?",
        student_answer="TCP is a reliable transport protocol.",
        max_marks=5.0
    )


def test_evaluation_saved_to_history(
    app_client, mock_engine,
    isolated_history, valid_submission, sample_result
):
    mock_engine.evaluate.return_value = sample_result

    response = app_client.post(
        "/evaluate", data=valid_submission
    )

    assert response.status_code == 200

    records = isolated_history.load_all()

    assert len(records) == 1
    assert records[0]["question"] == "What is TCP?"
    assert records[0]["awarded_marks"] == 4.0
    assert records[0]["percentage_score"] == 80.0


def test_dataset_failure(
    app_client, mock_engine,
    isolated_history, valid_submission
):
    mock_engine.evaluate.side_effect = DatasetLoaderError(
        "mock-private-dataset-path"
    )

    response = app_client.post(
        "/evaluate", data=valid_submission
    )

    assert response.status_code == 500
    assert b"Dataset Not Found or Corrupted" in response.data
    assert b"mock-private-dataset-path" not in response.data
    assert isolated_history.load_all() == []


def test_unexpected_evaluation_failure(
    app_client, mock_engine,
    isolated_history, valid_submission
):
    mock_engine.evaluate.side_effect = RuntimeError(
        "mock-private-api-key"
    )

    response = app_client.post(
        "/evaluate", data=valid_submission
    )

    assert response.status_code == 500
    assert b"Evaluation Processing Error" in response.data
    assert b"mock-private-api-key" not in response.data
    assert isolated_history.load_all() == []
