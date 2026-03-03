from __future__ import annotations

from typing import List

from presidio_analyzer import AnalyzerEngine, RecognizerResult

from core.schemas import Entity
from detectors.base import BaseDetector
from utils.logger import logger


class PresidioDetector(BaseDetector):
    """Detector que usa Microsoft Presidio para identificar PII.

    Implementa la interfaz `BaseDetector` y es asíncrono para encajar con el
    orquestador; internamente ejecuta el análisis de Presidio en un hilo de
    ejecución separado para no bloquear el bucle de eventos.
    """

    name = "presidio"

    def __init__(self, score_threshold: float = 0.5) -> None:
        self.engine = AnalyzerEngine()
        self.score_threshold = score_threshold

    async def detect(self, text: str, sensitivity: float) -> List[Entity]:
        # Presidio analyzer no es async, así que lo ejecutamos en un pool
        loop = __import__("asyncio").get_running_loop()
        results: List[RecognizerResult] = await loop.run_in_executor(
            None, self.engine.analyze, text, "es"  # idioma español por defecto
        )
        entities: List[Entity] = []
        for r in results:
            score = r.score
            if score < max(self.score_threshold, sensitivity):
                continue
            entities.append(Entity(type=r.entity_type, start=r.start, end=r.end, score=score, text=r.name))
        logger.debug("Presidio retornó %d entidades", len(entities))
        return entities
