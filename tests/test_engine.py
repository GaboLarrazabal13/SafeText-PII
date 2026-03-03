from __future__ import annotations

import asyncio

import pytest

from core.engine import SafeTextEngine
from core.schemas import DetectionResult, Entity
from detectors.base import BaseDetector
from utils.exceptions import DetectorError


class DummyDetector(BaseDetector):
    name = "dummy"

    async def detect(self, text: str, sensitivity: float) -> list[Entity]:
        # devuelve una entidad fija para pruebas
        if "fail" in text:
            raise DetectorError("test failure")
        return [Entity(type="TEST", start=0, end=4, score=0.99, text=text[:4])]


def test_engine_happy_path():
    engine = SafeTextEngine(detectors=[DummyDetector()])
    result = asyncio.get_event_loop().run_until_complete(engine.scan("abcd xyz", 0.1))
    assert isinstance(result, DetectionResult)
    assert result.anonymized_text == "[REDACTED:TEST] xyz"
    assert len(result.entities) == 1


def test_engine_detector_failure_logs(caplog):
    engine = SafeTextEngine(detectors=[DummyDetector()])
    caplog.set_level("ERROR")
    result = asyncio.get_event_loop().run_until_complete(engine.scan("fail please", 0.1))
    # aunque el detector lanza error, el motor devuelve un resultado válido
    assert result.anonymized_text == "fail please"
    assert result.entities == []
    assert "Detector dummy fall" in caplog.text


def test_presidio_detector_minimal():
    # intenta importar e instanciar; si la dependencia falla (problema de
    # pydantic/spacy en el entorno), marcamos el test como xfail.
    try:
        from detectors.presidio_detector import PresidioDetector
    except Exception as exc:  # pragma: no cover - ambiente no compatible
        import pytest

        pytest.skip(f"PresidioDetector no disponible: {exc}")

    det = PresidioDetector(score_threshold=0.0)
    results = asyncio.get_event_loop().run_until_complete(det.detect("hola mundo", 0.1))
    assert isinstance(results, list)
    for ent in results:
        assert hasattr(ent, "type")

