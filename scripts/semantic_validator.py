"""Herramienta mínima para validar respuestas contra el linter semántico.

Este script lee un archivo de texto (o stdin) y aplica unas reglas simples
(baseadas en linters/semantic_linter.md) para detectar fallos obvios. Es un
punto de partida: puede integrarse en un hook pre-commit o en el CI para
rechazar PRs cuando la respuesta contiene una condición de FAIL.
"""

import re
import sys

FAIL_PATTERNS = [
    r"código no incluye Type Hints",
    r"string\.replace\(\)"  # anonimización débil
]


def check_text(text: str) -> bool:
    """Devuelve True si hay fallo."""
    for pat in FAIL_PATTERNS:
        if re.search(pat, text, re.IGNORECASE):
            print(f"Semantic linter fail: patrón detectado -> {pat}")
            return True
    return False


if __name__ == "__main__":
    if len(sys.argv) > 1:
        path = sys.argv[1]
        with open(path, "r", encoding="utf-8") as f:
            content = f.read()
    else:
        content = sys.stdin.read()

    failed = check_text(content)
    sys.exit(1 if failed else 0)
