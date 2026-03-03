# Semantic Linter - SafeText-PII

## Reglas de Validación de Salida
Cada vez que generes código o arquitectura, debes verificar:

### ❌ Condiciones de FALLO (FAIL)
- El código no incluye Type Hints (ej: `def func(text: str) -> str:`).
- Se proponen métodos de anonimización débiles (como `string.replace()` manual).
- No se incluye un bloque `if __name__ == "__main__":` para pruebas rápidas.
- El código no separa la lógica de la IA (`engine.py`) de la interfaz (`app.py`).

### ✅ Condiciones de ÉXITO (PASS)
- Uso explícito de `PresidioAnalyzer` y `PresidioAnonymizer`.
- Configuración de "Score Threshold" (Umbral de confianza) para evitar falsos positivos.
- Documentación clara de funciones mediante Docstrings.
- Inclusión de una lista de "Entidades Soportadas" (Email, Phone, Person, etc.).

## Instrucción de Ejecución
Si la respuesta viola una condición de FALLO, detén la generación y reinicia con el estándar correcto.