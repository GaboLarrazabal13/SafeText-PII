# SafeText-PII: Motor de Detección y Anonimización de Datos Sensibles

## 📋 Índice

1. [¿Qué es SafeText-PII?](#qué-es-safetext-pii)
2. [¿Por qué existe?](#por-qué-existe)
3. [Estructura del proyecto](#estructura-del-proyecto)
4. [Cómo funciona](#cómo-funciona)
5. [Guía de pruebas](#guía-de-pruebas)
6. [Casos de uso en la vida real](#casos-de-uso-en-la-vida-real)
7. [Instalación y ejecución](#instalación-y-ejecución)

---

## ¿Qué es SafeText-PII?

**SafeText-PII** es una herramienta de software que identifica y oculta información personal sensible (PII: Personally Identifiable Information) en textos. 

**Ejemplo práctico:**

```
ENTRADA:  "Mi nombre es Juan Pérez, mi correo es juan@example.com"
SALIDA:   "Mi nombre es [REDACTED:PERSON], mi correo es [REDACTED:EMAIL]"
```

El motor **detecta** dónde están los datos sensibles y los **anonimiza** automáticamente, sin que una persona tenga que hacerlo manualmente.

---

## ¿Por qué existe?

### El problema que resuelve

Las empresas manejan millones de textos que contienen información privada:
- Emails de clientes
- Nombres y teléfonos en documentos
- Números de identificación (pasaporte, DNI)
- Direcciones de vivienda

**Riesgos si no se protegen:**
- Sanciones legales (GDPR en Europa, LGPD en América Latina, etc.)
- Fugas de datos que exponen clientes
- Pérdida de confianza pública
- Incumplimiento de normas de privacidad

**SafeText-PII automatiza la solución:** en lugar de que un empleado lea cada documento y borre manualmente la información sensible, el motor lo hace en milisegundos y sin errores.

---

## Estructura del proyecto

```
SafeText-PII/
├── core/                    # Núcleo del motor
│   ├── engine.py           # Orquestador principal (ejecuta detectores)
│   └── schemas.py          # Estructura de datos (Pydantic)
│
├── detectors/              # Plugins de detección
│   ├── base.py            # Contrato que todo detector debe cumplir
│   └── presidio_detector.py # Detector usando Microsoft Presidio
│
├── utils/                  # Herramientas auxiliares
│   ├── logger.py          # Configuración de logs
│   └── exceptions.py      # Excepciones personalizadas
│
├── tests/                 # Pruebas unitarias
│   └── test_engine.py    # Tests del motor y detectores
│
├── scripts/               # Herramientas de validación
│   └── semantic_validator.py # Valida calidad de código
│
├── app.py                # Interfaz con Streamlit (UI web)
├── requirements.txt      # Dependencias de producción
├── requirements-dev.txt  # Dependencias para desarrollo/testing
├── Dockerfile           # Instrucciones para empaquetar en Docker
├── manual_test.py       # Script para pruebas manuales
└── .github/workflows/   # Automatización en GitHub
    ├── ci.yml           # Ejecuta tests en cada push
    └── pr-validator.yml # Valida calidad de PRs
```

### ¿Por qué cada archivo?

| Archivo/Carpeta | Función | Razón |
|---|---|---|
| `core/engine.py` | Orquestador del motor | Coordina múltiples detectores en paralelo sin que uno falle todo |
| `detectors/base.py` | Interfaz estándar | Permite agregar nuevos detectores sin cambiar el código base |
| `presidio_detector.py` | Detector con IA | Usa Microsoft Presidio para reconocimiento de entidades avanzado |
| `tests/` | Pruebas automatizadas | Garantiza que cambios futuros no rompan funcionamiento |
| `app.py` | Interfaz visual | Usuarios sin conocimiento técnico pueden usar el motor |
| `Dockerfile` | Empaquetado | Funciona en cualquier máquina sin instalar dependencias |
| `ci.yml` | Integración continua | Ejecuta pruebas automáticamente en cada cambio |
| `pr-validator.yml` | Validación de calidad | Bloquea cambios que no cumplan estándares |

---

## Cómo funciona

### Flujo de datos (paso a paso)

```
1. ENTRADA: Texto sin procesar
                ↓
2. ORCHESTRATOR (engine.py)
   - Divide el trabajo entre detectores
   - Los ejecuta en paralelo (rápido)
   - Captura errores (robusto)
                ↓
3. DETECTORES (ejecutan simultáneamente)
   - Presidio Detector: identifica nombres, emails, etc.
   - Regex Detector (si existe): busca patrones específicos
   - Custom Detector (si existe): lógica de negocio particular
                ↓
4. CONSOLIDACIÓN
   - Junta resultados de todos los detectores
   - Evita duplicados y solapamientos
   - Valida con Pydantic (estructura segura)
                ↓
5. ANONIMIZACIÓN
   - Reemplaza spans de texto con [REDACTED:TIPO]
   - Preserva estructura original
                ↓
6. SALIDA: Texto anonimizado + mapa de entidades
```

### Ejemplo en código

```python
from core.engine import SafeTextEngine
from detectors.presidio_detector import PresidioDetector
import asyncio

# crear motor con detector
engine = SafeTextEngine([PresidioDetector(score_threshold=0.6)])

# procesar texto
resultado = asyncio.run(engine.scan(
    "Mi nombre es María García. Llámame al +34 123 456 789",
    sensitivity=0.5
))

# resultado:
# - anonymized_text: "Mi nombre es [REDACTED:PERSON]. Llámame al [REDACTED:PHONE_NUMBER]"
# - entities: [{type: "PERSON", start: 11, end: 23, ...}, ...]
```

### Características de seguridad

✅ **Zero data leak:** El texto original nunca se guarda en logs  
✅ **Type hints:** Todo código es verificado con mypy  
✅ **Error handling:** Si un detector falla, otro sigue trabajando  
✅ **Validación:** Pydantic asegura estructura de datos correcta  

---

## Guía de pruebas

### 1️⃣ Prueba manual en local (sin Docker)

```bash
# activar entorno
. venv\Scripts\Activate.ps1

# ejecutar script de prueba
python manual_test.py
```

**Resultado esperado:**
```
============================================================
PRUEBA MANUAL DEL MOTOR SAFETEXT-PII
============================================================

[Prueba 1]
Entrada: Mi correo es juan@example.com y el tuyo es maria@test.org
----------------------------------------
Texto anonimizado: Mi correo es [REDACTED:EMAIL] y el tuyo es [REDACTED:EMAIL]  
Entidades encontradas: 2
  - Tipo: EMAIL, Posición: [13:29], Confianza: 0.95
```

### 2️⃣ Pruebas unitarias (pytest)

```bash
. venv\Scripts\Activate.ps1
python -m pytest -q
```

**Resultado esperado:**
```
2 passed, 1 skipped, 2 warnings in 2.21s
```

Estos tests verifican:
- El motor carga detectores correctamente
- Procesa texto sin crashes
- Maneja errores de detectores sin propagarlos

### 3️⃣ Interfaz visual (Streamlit)

```bash
. venv\Scripts\Activate.ps1
streamlit run app.py
```

Luego abre `http://localhost:8501` en el navegador:
- Pega texto en el área de entrada
- Ajusta el slider de sensibilidad
- Haz clic en "Escanear"
- Ve el resultado anonimizado y la lista de entidades

### 4️⃣ Validador semántico

Simula lo que hace el PR-bot en GitHub:

```bash
# texto que FALLA
echo "código no incluye Type Hints" > test.txt
python scripts/semantic_validator.py test.txt
# sale: código 1 (error)

# texto que PASA
echo "todo correcto" > test.txt
python scripts/semantic_validator.py test.txt
# sale: código 0 (éxito)
```

### 5️⃣ Prueba en Docker

```bash
# construir imagen
docker build -t safetext-pii:local .

# ejecutar UI dentro del contenedor
docker run -p 8501:8501 safetext-pii:local

# luego: abre http://localhost:8501
```

---

## Casos de uso en la vida real

### 1. **Plataforma de soporte al cliente (Contact Center)**

**Situación:** Un empleado atiende llamadas de clientes y toma notas.

```
NOTA ORIGINAL:
"Cliente: Ana García (DNI: 12345678A)
Teléfono: +34 666 777 888
Desea cambiar dirección a: Calle Principal 42, Madrid"

↓ SAFETEXT-PII ↓

NOTA ANONIMIZADA:
"Cliente: [REDACTED:PERSON] (DNI: [REDACTED:ID_NUMBER])
Teléfono: [REDACTED:PHONE]
Desea cambiar dirección a: [REDACTED:ADDRESS]"
```

**Beneficio:** La empresa cumple GDPR; si la base de datos se filtra, no expone datos de clientes.

---

### 2. **Procesamiento de solicitudes de empleo**

**Situación:** Recursos Humanos recibe CVs de miles de candidatos.

```
CV ORIGINAL:
"Nombre: Carlos López
Email: carlos.lopez@gmail.com
Teléfono: +55 11 98765-4321
Años de experiencia: 5"

↓ SAFETEXT-PII ↓

CV ANONIMIZADO:
"Nombre: [REDACTED:PERSON]
Email: [REDACTED:EMAIL]
Teléfono: [REDACTED:PHONE]
Años de experiencia: 5"
```

**Beneficio:** HR puede evaluar CVs sin sesgos basados en nombre/nacionalidad (diversidad).

---

### 3. **Publicación de testimonios de clientes**

**Situación:** Empresa quiere publicar historias de usuarios en su web/marketing.

```
TESTIMONIO ORIGINAL:
"Compré con Juan Martínez, email: juan.martinez@email.com. 
Mi dirección es: Avenida Siempre Viva 123, Barcelona 08002"

↓ SAFETEXT-PII ↓

TESTIMONIO PUBLICABLE:
"Compré con [REDACTED:PERSON], email: [REDACTED:EMAIL]. 
Mi dirección es: [REDACTED:ADDRESS]"
```

**Beneficio:** Publicar historias reales sin exponer datos privados.

---

### 4. **Cumplimiento normativo (auditorías)**

**Situación:** Empresa debe demostrar que trata datos sensibles conforme a ley.

```
LOGS DE APLICACIÓN (antes):
"User juan@example.com logged in at 10:23"
"Payment for client 12345 completed"

↓ SAFETEXT-PII ↓

LOGS SANITIZADOS:
"User [REDACTED:EMAIL] logged in at 10:23"
"Payment for client [REDACTED:ID] completed"
```

**Beneficio:** Auditoría segura sin exponer información de producción.

---

### 5. **Análisis de datos para IA (ML training)**

**Situación:** Empresa entrena un modelo de NLP con textos de clientes.

```
DATASET ORIGINAL (RIESGOSO):
- Millones de emails con datos personales
- Direcciones reales
- Teléfonos de usuarios

↓ SAFETEXT-PII ↓

DATASET LIMPIO:
- Emails con [REDACTED:EMAIL]
- Direcciones con [REDACTED:ADDRESS]
- Teléfonos con [REDACTED:PHONE]
```

**Beneficio:** Entrenar IA sin filtrar datos privados a terceros.

---

## Instalación y ejecución

### Instalación local

```bash
# 1. Clonar repositorio
git clone https://github.com/GaboLarrazabal13/SafeText-PII.git
cd SafeText-PII

# 2. Crear entorno virtual
python -m venv venv
. venv\Scripts\Activate.ps1   # Windows PowerShell
# o: source venv/bin/activate  # Linux/Mac

# 3. Instalar dependencias
pip install -r requirements.txt

# 4. Correr la app
streamlit run app.py

# 5. Abrir navegador en http://localhost:8501
```

### Con Docker

```bash
# 1. Construir
docker build -t safetext-pii:local .

# 2. Ejecutar
docker run -p 8501:8501 safetext-pii:local

# 3. Abrir http://localhost:8501
```

### Desde Docker Hub (sin construir)

```bash
docker run -p 8501:8501 GaboLarrazabal13/safetext-pii:latest
```

---

## Resumen

| Aspecto | Descripción |
|---|---|
| **¿Qué hace?** | Detecta y oculta información personal en textos |
| **¿Por qué?** | Cumplir regulaciones de privacidad y proteger datos |
| **¿Cómo?** | Usa Microsoft Presidio + arquitectura modular escalable |
| **¿Quién lo usa?** | Contact centers, HR, marketing, auditoría, research |
| **¿Qué protege?** | Emails, teléfonos, nombres, direcciones, IDs, etc. |
| **¿Dónde funciona?** | Local, Docker, cloud (cualquier lugar con Python) |

---

## Soporte

- **Docs técnicas:** Lee [AGENTS.md](AGENTS.md) y [.github/instructions](../.github/instructions/)
- **Issues:** Reporta en GitHub
- **Tests:** Ejecuta `pytest -q` para verificar todo funciona
- **Manual:** Prueba con `python manual_test.py`

¡SafeText-PII mantiene tus datos seguros! 🔒
