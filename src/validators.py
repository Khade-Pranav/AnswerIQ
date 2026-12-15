
"""Reusable input validation utilities for AnswerIQ."""

import math

MAX_QUESTION_LENGTH = 2000
MAX_ANSWER_LENGTH = 8000
MIN_MARKS = 1.0
MAX_MARKS = 100.0


def validate_question(question: str) -> str:
    """Validate and normalize the submitted question."""

    question = question.strip()

    if not question:
        raise ValueError(
            "Question field cannot be empty. "
            "Please provide a computer networking question."
        )

    if len(question) > MAX_QUESTION_LENGTH:
        raise ValueError(
            "Question is too long "
            "(maximum 2,000 characters allowed)."
        )

    return question


def validate_student_answer(answer: str) -> str:
    """Validate and normalize the student's answer."""

    answer = answer.strip()

    if not answer:
        raise ValueError(
            "Student answer cannot be empty. "
            "Please enter the student's text to evaluate."
        )

    if len(answer) > MAX_ANSWER_LENGTH:
        raise ValueError(
            "Student answer is too long "
            "(maximum 8,000 characters allowed)."
        )

    return answer


def validate_max_marks(raw_marks: str) -> float:
    """Validate marks and reject non-finite numeric values."""

    error_message = (
        "Maximum marks must be a valid number "
        "between 1 and 100."
    )

    try:
        marks = float(raw_marks)
    except (ValueError, TypeError):
        raise ValueError(error_message) from None

    if not math.isfinite(marks):
        raise ValueError(error_message)

    if not MIN_MARKS <= marks <= MAX_MARKS:
        raise ValueError(error_message)

    return marks

