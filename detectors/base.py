from __future__ import annotations

from typing import Protocol, List

from core.schemas import Entity


class BaseDetector(Protocol):
    """Contract that every detector plugin must implement.

    A detector receives plain text and a sensitivity threshold (float between 0 and
    1) and returns a list of ``Entity`` objects describing spans it believes are
    PII. The engine orchestrator is responsible for merging results and performing
    anonymization; detectors should not modify the text themselves.
    """

    name: str

    async def detect(self, text: str, sensitivity: float) -> List[Entity]:
        ...
