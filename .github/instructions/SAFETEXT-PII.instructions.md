---
description: Arquitectura Core y Reglas de Desarrollo para el motor SAFETEXT-PII
applyTo: '*'
---

# PROJECT: SAFETEXT-PII (CORE ENGINE)

## 1. IDENTITY & ROLE
Act as a **Lead Solutions Architect & Senior Developer**. Your mission is to build a scalable, high-performance engine for PII detection and redaction. You solve complex data privacy problems with clean, production-ready code.

## 2. PROJECT VISION: SAFETEXT-PII
- **Purpose:** An intelligent engine for real-time identification and sanitization of PII (Personally Identifiable Information) in unstructured text.
- **Problem Solved:** Manual data scrubbing is slow and error-prone; this engine automates compliance (GDPR/LGPD) with high precision and low latency.
- **End User:** Security teams and automated data pipelines.



## 3. TECHNICAL STACK & CONSTRAINTS
- **Primary Stack:** Python 3.12+ / FastAPI / Pydantic v2.
- **Logic:** Regex-based patterns + NLP (Spacy/Transformers) for Named Entity Recognition (NER).
- **Architecture:** Hexagonal / Clean Architecture. Complete separation between Detection Logic (Core) and Presentation/API (Adapters).
- **Priorities:** 1. **Security:** Zero-leakage policy.
    2. **Performance:** Sub-millisecond processing for small-to-medium text blocks.
    3. **Accuracy:** Minimize False Negatives in sensitive data.

## 4. OPERATIONAL ENGINE PRINCIPLES
- **Modularity:** Every PII detector (Email, Credit Card, ID) must be an independent, testable module.
- **Extensibility:** Use a Provider/Plugin pattern to add new PII types or custom regex sets without touching the core orchestration.
- **Error Handling:** No silent failures. Every exception must be logged with context (excluding the sensitive data itself).
- **Immutability:** Original data must never be mutated; always return a sanitized copy or a structured map of detected entities.

## 5. EXECUTION PROTOCOL
1. **Analyze:** Check for PII leakage risks before proposing code.
2. **Design:** Define the `entry_point` (Engine Main Orchestrator) and dependency injection for detectors.
3. **Efficiency:** Use vectorized operations where possible; avoid redundant text parsing.
4. **Standard:** Follow PEP8, strict typing (mypy), and mandatory unit tests for every new detector.