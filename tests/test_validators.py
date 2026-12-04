
"""Unit tests for AnswerIQ input validation."""

import pytest

from src.validators import (
    validate_question,
    validate_student_answer,
    validate_max_marks,
    MAX_QUESTION_LENGTH,
    MAX_ANSWER_LENGTH,
)


class TestQuestionValidation:
    """Tests for question validation."""

    def test_valid_question(self):
        assert validate_question("What is TCP?") == "What is TCP?"

    def test_whitespace_normalization(self):
        assert validate_question("  What is TCP?  ") == "What is TCP?"

    @pytest.mark.parametrize("question", ["", "   "])
    def test_empty_question(self, question):
        with pytest.raises(ValueError, match="cannot be empty"):
            validate_question(question)

    def test_maximum_question_length(self):
        question = "a" * MAX_QUESTION_LENGTH
        assert validate_question(question) == question

    def test_question_length_exceeded(self):
        with pytest.raises(ValueError, match="too long"):
            validate_question("a" * (MAX_QUESTION_LENGTH + 1))


class TestStudentAnswerValidation:
    """Tests for student answer validation."""

    def test_valid_answer(self):
        answer = "TCP is a transport layer protocol."
        assert validate_student_answer(answer) == answer

    def test_whitespace_normalization(self):
        assert validate_student_answer("  TCP  ") == "TCP"

    @pytest.mark.parametrize("answer", ["", "   "])
    def test_empty_answer(self, answer):
        with pytest.raises(ValueError, match="cannot be empty"):
            validate_student_answer(answer)

    def test_maximum_answer_length(self):
        answer = "a" * MAX_ANSWER_LENGTH
        assert validate_student_answer(answer) == answer

    def test_answer_length_exceeded(self):
        with pytest.raises(ValueError, match="too long"):
            validate_student_answer("a" * (MAX_ANSWER_LENGTH + 1))


class TestMarksValidation:
    """Tests for numeric marks validation."""

    @pytest.mark.parametrize(
        "raw_marks, expected",
        [
            ("5", 5.0),
            ("7.5", 7.5),
            ("1", 1.0),
            ("100", 100.0),
        ],
    )
    def test_valid_marks(self, raw_marks, expected):
        assert validate_max_marks(raw_marks) == expected

    @pytest.mark.parametrize(
        "raw_marks",
        [
            "0",
            "0.5",
            "-5",
            "101",
            "abc",
            "",
            "NaN",
            "inf",
            "-inf",
            None,
        ],
    )
    def test_invalid_marks(self, raw_marks):
        with pytest.raises(ValueError, match="between 1 and 100"):
            validate_max_marks(raw_marks)
