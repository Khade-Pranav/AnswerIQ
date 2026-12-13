
"""Application health and readiness monitoring."""

from typing import Dict, Any


def check_evaluator_readiness(
    evaluator
) -> Dict[str, Any]:
    """Inspect the initialized evaluation engine."""

    dataset_ready = bool(evaluator.records)

    retriever_ready = evaluator.retriever is not None

    semantic_ready = evaluator.semantic_matcher is not None

    ready = (
        dataset_ready
        and retriever_ready
        and semantic_ready
    )

    return {
        "status": "ready" if ready else "not_ready",
        "service": "AnswerIQ",
        "checks": {
            "dataset": dataset_ready,
            "retriever": retriever_ready,
            "semantic_matcher": semantic_ready
        }
    }
