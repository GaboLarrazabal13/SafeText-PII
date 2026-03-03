from __future__ import annotations

import asyncio
import logging
from typing import List

from pydantic import ValidationError

from core.schemas import DetectionResult, Entity
from detectors.base import BaseDetector
from utils.logger import logger


class SafeTextEngine:
    """Orquestador principal del motor SafeText-PII.

    Recibe una lista de implementaciones de ``BaseDetector`` y coordina el
    análisis asíncrono del texto de entrada.  La arquitectura favorece la
    inyección de dependencias para que sea trivial agregar detectores nuevos
    (regex, NLP, etc.) sin cambiar el núcleo.
    """

    def __init__(self, detectors: List[BaseDetector]) -> None:
        self.detectors = detectors

    async def scan(self, text: str, sensitivity: float) -> DetectionResult:
        """Analiza el texto y devuelve un ``DetectionResult`` validado por Pydantic.

        - ``text``: texto plano a procesar
        - ``sensitivity``: valor en [0,1] que los detectores pueden usar para
          afinar su umbral de confianza.

        El motor lanza cada detector en paralelo y captura excepciones para
        garantizar que ningún detector falle todo el flujo.
        """
        # lanzar todos los detectores simultáneamente
        tasks = [self._run_detector(d, text, sensitivity) for d in self.detectors]
        raw_results = await asyncio.gather(*tasks, return_exceptions=True)

        entities: List[Entity] = []
        for result in raw_results:
            if isinstance(result, Exception):
                # error ya fue loggeado en _run_detector
                continue
            entities.extend(result)

        anonymized = self._anonymize_text(text, entities)

        try:
            return DetectionResult(anonymized_text=anonymized, entities=entities)
        except ValidationError as exc:
            logger.error("Salida inválida al crear DetectionResult: %s", exc)
            # no podemos devolver algo corrupto; propagar el error para que el
            # caller pueda manejarlo explícitamente
            raise

    async def _run_detector(
        self, detector: BaseDetector, text: str, sensitivity: float
    ) -> List[Entity]:
        try:
            return await detector.detect(text, sensitivity)
        except Exception as exc:  # noqa: BLE001 - catch any detector error
            logger.exception(
                "Detector %s falló durante la ejecución", detector.name, exc_info=exc
            )
            return []

    def _anonymize_text(self, text: str, entities: List[Entity]) -> str:
        """Reemplaza las entidades detectadas por un placeholder seguro.

        Las entidades se procesan en orden inverso para no invalidar los
        offsets de posicionamiento en el texto original.
        """
        segments = []
        last_idx = 0
        # ordenar por inicio para procesar en orden
        for ent in sorted(entities, key=lambda e: e.start):
            if ent.start < last_idx:
                # solapamiento; omitir o ajustar según política
                continue
            segments.append(text[last_idx : ent.start])
            segments.append(f"[REDACTED:{ent.type}]")
            last_idx = ent.end
        segments.append(text[last_idx:])
        return "".join(segments)
