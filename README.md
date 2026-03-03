# SafeText-PII

Motor modular para detección y anonimización de PII usando Microsoft Presidio.

## Estructura

```
core/           # Lógica central (engine, esquemas)
detectors/      # Plugins de detección (Presidio, regex, etc.)
utils/          # Logger, excepciones, helpers
tests/          # Pytest para el motor
requirements.txt
README.md
```

## Setup

```bash
python -m venv venv
source venv/bin/activate  # o `venv\Scripts\activate` en Windows
pip install -r requirements.txt        # runtime deps
# para desarrollo/probar se usan:
# pip install -r requirements-dev.txt
python -m spacy download es_core_news_lg  # ya incluido en requirements
```
## Uso básico

```python
from core.engine import SafeTextEngine
from detectors.presidio_detector import PresidioDetector

engine = SafeTextEngine([PresidioDetector(score_threshold=0.6)])
result = asyncio.run(engine.scan("Mi nombre es Juan Pérez", 0.5))
print(result.anonymized_text)
```

## Testing

```bash
pytest
```

## Extensión

Para agregar un detector nuevo, implemente `detectors.base.BaseDetector` y páselo al
motor. El texto no se reescanea; cada detector recibe la cadena original.

## Validación semántica

El repositorio incluye un pequeño comprobador en `scripts/semantic_validator.py`
que puede ejecutarse sobre respuestas o archivos de texto. Se ejecuta en el CI y
puede integrarse en hooks o bots de PR para garantizar que las soluciones no
violenten el `linters/semantic_linter.md`.
