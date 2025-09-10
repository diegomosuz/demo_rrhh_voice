import streamlit as st
from rag import RAGStore
from agents import llm_answer, compliance_check
from crm import init_db, log_ticket
import speech_recognition as sr
from gtts import gTTS
import os, tempfile

# --- Inicialización ---
rag = RAGStore()
rag.build("data")
init_db()  # CREA la tabla "tickets" si no existe

st.set_page_config(page_title="Agente Virtual con Voz", layout="centered")
st.title("🎤🤖 Demo Agente Virtual RRHH/E-commerce con Voz")

# --- Entrada de voz ---
if "query" not in st.session_state:
    st.session_state["query"] = ""

if st.button("🎙️ Hablar"):
    r = sr.Recognizer()
    with sr.Microphone() as source:
        st.info("Hablá ahora...")
        audio = r.listen(source)
        try:
            text = r.recognize_google(audio, language="es-AR")
            st.session_state["query"] = text  # GUARDA en sesión
            st.success(f"Texto transcrito: {text}")
        except Exception as e:
            st.error(f"Error al transcribir: {e}")

# También permitir escribir manualmente
text_input = st.text_input("O escribí tu consulta:", value=st.session_state["query"])
if text_input:
    st.session_state["query"] = text_input

# --- Procesamiento ---
if st.button("⚡ Procesar") and st.session_state["query"]:
    query = st.session_state["query"]
    with st.spinner("Generando respuesta..."):
        ctxs = rag.search(query, k=2)
        context = "\n---\n".join(ctxs)
        answer = llm_answer(query, context)
        checked = compliance_check(answer)

        st.subheader("Respuesta")
        st.write(checked)

        # --- Respuesta por voz ---
        tts = gTTS(checked, lang="es")
        tmp_file = tempfile.NamedTemporaryFile(delete=False, suffix=".mp3")
        tts.save(tmp_file.name)
        st.audio(tmp_file.name)

        # --- Registro en CRM ---
        log_ticket("user123", query, checked, context, "OK")
        st.success("✅ Ticket registrado en CRM (SQLite).")

