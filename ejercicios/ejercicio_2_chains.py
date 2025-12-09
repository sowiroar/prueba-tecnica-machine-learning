"""
EJERCICIO 2: Cadenas (Chains) Simples

OBJETIVO:
- Crear una cadena que genere preguntas y respuestas sobre un tema
- Usar SequentialChain o LLMChain de LangChain
- Formatear la salida de manera legible

INSTRUCCIONES:
1. Crea una cadena que tome un tema como entrada
2. La cadena debe generar 3 preguntas sobre ese tema
3. Para cada pregunta, generar una respuesta
4. Formatear todo en un formato legible (JSON, markdown, o texto estructurado)

REQUISITOS:
- Usar LangChain Chains (LLMChain, SequentialChain, o SimpleSequentialChain)
- Las preguntas deben ser relevantes al tema
- Las respuestas deben ser coherentes y completas
- La salida debe estar bien formateada
"""

from langchain.chains import LLMChain, SequentialChain
from langchain.prompts import PromptTemplate
from langchain_openai import ChatOpenAI
from typing import List, Dict
import json

def crear_cadena_preguntas_respuestas(llm):
    """
    Crea una cadena que genera preguntas y respuestas sobre un tema.
    
    Args:
        llm: Modelo de lenguaje configurado
    
    Returns:
        Chain configurada
    """
    # TODO: Crear el prompt template para generar preguntas
    # TODO: Crear el prompt template para generar respuestas
    # TODO: Crear la cadena usando SequentialChain o LLMChain
    pass

def procesar_tema(tema: str, cadena) -> Dict[str, any]:
    """
    Procesa un tema y genera preguntas con sus respuestas.
    
    Args:
        tema: Tema sobre el cual generar preguntas
        cadena: Cadena configurada
    
    Returns:
        Dict con estructura:
        {
            'tema': str,
            'preguntas': [
                {'pregunta': str, 'respuesta': str},
                ...
            ]
        }
    """
    # TODO: Ejecutar la cadena con el tema
    # TODO: Parsear y formatear la salida
    pass

def formatear_salida(resultado: Dict) -> str:
    """
    Formatea el resultado en un formato legible.
    
    Args:
        resultado: Dict con preguntas y respuestas
    
    Returns:
        String formateado (puede ser markdown, JSON, o texto)
    """
    # TODO: Formatear la salida de manera legible
    pass

# Ejemplo de uso
if __name__ == "__main__":
    # Configura el modelo
    llm = ChatOpenAI(temperature=0.7, model_name="gpt-3.5-turbo")
    
    # Crea la cadena
    cadena = crear_cadena_preguntas_respuestas(llm)
    
    # Prueba con un tema
    tema = "Machine Learning"
    resultado = procesar_tema(tema, cadena)
    
    # Muestra el resultado formateado
    print(formatear_salida(resultado))

