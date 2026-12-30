"""Local AI enhancement — no external API calls.

This module provides a deterministic fallback for financial Q&A.
All enhancement is done locally without external LLM dependencies.
"""

from app.services.intelligence import analyze_finances


async def enhance_answer_with_llm(question: str, deterministic_answer: str, report: dict) -> str:
    """Local-only enhancement: returns deterministic answer with structured data.

    In the original implementation this called an external LLM.
    This version always returns the deterministic answer (no external API).
    """
    return deterministic_answer