import streamlit as st
import asyncio

from core.engine import SafeTextEngine
from detectors.presidio_detector import PresidioDetector

st.title("SafeText-PII")
text = st.text_area("Texto a analizar")
threshold = st.slider("Sensibilidad", 0.0, 1.0, 0.5)

if st.button("Escanear") and text:
    engine = SafeTextEngine([PresidioDetector(score_threshold=threshold)])
    result = asyncio.run(engine.scan(text, threshold))
    st.subheader("Texto anonimizado")
    st.write(result.anonymized_text)
    st.subheader("Entidades detectadas")
    st.json([e.dict() for e in result.entities])
