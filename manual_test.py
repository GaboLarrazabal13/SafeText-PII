#!/usr/bin/env python3
"""Prueba manual del motor SafeText-PII sin Streamlit."""

import asyncio
from core.engine import SafeTextEngine
from detectors.base import BaseDetector
from core.schemas import Entity


class TestDetector(BaseDetector):
    """Detector de prueba que simula encontrar información sensible."""
    
    name = "test-detector"
    
    async def detect(self, text: str, sensitivity: float) -> list[Entity]:
        # simula encontrar emails
        import re
        entities = []
        for match in re.finditer(r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b', text):
            entities.append(Entity(
                type="EMAIL",
                start=match.start(),
                end=match.end(),
                score=0.95,
                text=match.group()
            ))
        return entities


async def main():
    print("=" * 60)
    print("PRUEBA MANUAL DEL MOTOR SAFETEXT-PII")
    print("=" * 60)
    
    # crear motor con el detector de prueba
    engine = SafeTextEngine([TestDetector()])
    
    # textos de prueba
    test_cases = [
        "Mi correo es juan@example.com y el tuyo es maria@test.org",
        "Contacta a soporte@empresa.es para más info",
        "Este texto no tiene emails"
    ]
    
    for i, text in enumerate(test_cases, 1):
        print(f"\n[Prueba {i}]")
        print(f"Entrada: {text}")
        print("-" * 40)
        
        result = await engine.scan(text, sensitivity=0.5)
        
        print(f"Texto anonimizado: {result.anonymized_text}")
        print(f"Entidades encontradas: {len(result.entities)}")
        for ent in result.entities:
            print(f"  - Tipo: {ent.type}, Posición: [{ent.start}:{ent.end}], Confianza: {ent.score:.2f}")
    
    print("\n" + "=" * 60)
    print("✓ PRUEBA COMPLETADA EXITOSAMENTE")
    print("=" * 60)


if __name__ == "__main__":
    asyncio.run(main())
