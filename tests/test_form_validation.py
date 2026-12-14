
"""Integration tests for evaluation form validation."""

import pytest

from src.validators import (
    MAX_QUESTION_LENGTH,
    MAX_ANSWER_LENGTH
)


@pytest.mark.parametrize(
    "field, value",
    [
        ("question", ""),
        ("question", "   "),
        ("student_answer", ""),
        ("student_answer", "   "),
        ("max_marks", ""),
        ("max_marks", "abc"),
        ("max_marks", "0"),
        ("max_marks", "101"),
        ("max_marks", "NaN"),
        ("question", "x" * (MAX_QUESTION_LENGTH + 1)),
        ("student_answer", "x" * (MAX_ANSWER_LENGTH + 1))
    ]
)
def test_invalid_submission(
    app_client,
    mock_engine,
    isolated_history,
    valid_submission,
    field,
    value
):
    """Invalid input must not trigger evaluation or persistence."""

    valid_submission[field] = value

    response = app_client.post(
        "/evaluate",
        data=valid_submission
    )

    assert response.status_code == 400

    assert b"banner-error" in response.data

    mock_engine.evaluate.assert_not_called()

    assert isolated_history.load_all() == []
