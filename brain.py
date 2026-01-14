# Instala primero la librería de integración si no la tienes
# pip install langchain-groq langchain-huggingface

from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
import os
from dotenv import load_dotenv

load_dotenv()


def generar_contenido(tema, plataforma, audiencia, proveedor, modelo_llm):
    # Configurar el LLM según el proveedor
    if proveedor == "Groq":
        llm = ChatGroq(
            temperature=0.7,
            model_name=modelo_llm,
            groq_api_key=os.getenv("GROQ_API_KEY"),
        )
    elif proveedor == "Hugging Face":
        # Hugging Face con endpoint conversacional
        # Primero crear el endpoint base
        llm_engine = HuggingFaceEndpoint(
            repo_id=modelo_llm,
            huggingfacehub_api_token=os.getenv("HUGGINGFACEHUB_API_TOKEN"),
            temperature=0.7,
            max_new_tokens=500,
        )
        # Luego envolver con ChatHuggingFace para usar endpoint conversacional
        llm = ChatHuggingFace(llm=llm_engine)

    template = """
    Eres un experto en marketing digital. Crea contenido para {plataforma}.
    Tema: {tema}
    Audiencia: {audiencia}
    
    Formato: Respetar el estilo de la plataforma, usar emojis y ser persuasivo.
    """

    prompt = PromptTemplate(
        input_variables=["tema", "plataforma", "audiencia"], template=template
    )

    chain = prompt | llm
    response = chain.invoke(
        {"tema": tema, "plataforma": plataforma, "audiencia": audiencia}
    )

    return response.content
