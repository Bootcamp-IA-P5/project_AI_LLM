import streamlit as st
from brain import generar_contenido

st.set_page_config(page_title="Digital Content AI Generator", page_icon="📝")

st.title("🚀 Generador de Contenido IA")
st.subheader("Fase 1: Nivel Esencial")

# Formulario de entrada
# --- EN EL SIDEBAR ---
with st.sidebar:
    st.header("Configuración de IA")
    proveedor = st.selectbox("Proveedor", ["Groq", "Hugging Face"])

    if proveedor == "Groq":
        # Selector de modelo Groq
        modelo_llm = st.selectbox(
            "Modelo Groq",
            ["llama-3.3-70b-versatile", "llama-3.1-8b-instant"],
        )
    else:
        # Modelo de Hugging Face
        modelo_llm = "zai-org/GLM-4.7"

    st.divider()
    plataforma = st.selectbox(
        "Plataforma", ["Blog", "Twitter/X", "LinkedIn", "Instagram", "Infantil"]
    )
    audiencia = st.text_input(
        "Audiencia (ej: Estudiantes de cocina, CEOs...)", "Público general"
    )

tema = st.text_area(
    "¿Sobre qué quieres escribir?", placeholder="Escribe el tema aquí..."
)

if st.button("Generar Contenido"):
    if tema:
        with st.spinner("Escribiendo..."):
            resultado = generar_contenido(
                tema, plataforma, audiencia, proveedor, modelo_llm
            )
            st.markdown("---")
            st.write(resultado)
            st.download_button(
                label="Descargar texto",
                data=resultado,
                file_name="contenido_generado.txt",
                mime="text/plain",
            )
    else:
        st.warning("Por favor, introduce un tema.")
