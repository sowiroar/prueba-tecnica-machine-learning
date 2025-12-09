"""
EJERCICIO 3: Prompts y Templates

OBJETIVO:
- Crear un sistema de prompts personalizables
- Usar PromptTemplate de LangChain
- Adaptar respuestas según el estilo y contexto

INSTRUCCIONES:
1. Crea templates de prompts para diferentes estilos (formal, informal, técnico)
2. Implementa una función que genere respuestas adaptadas al contexto
3. Permite combinar estilo y contexto en un solo prompt

REQUISITOS:
- Usar PromptTemplate de LangChain
- Al menos 3 estilos diferentes (formal, informal, técnico)
- Los prompts deben ser reutilizables y modulares
- La función debe validar los parámetros de entrada
"""

from langchain.prompts import PromptTemplate
from langchain_openai import ChatOpenAI
from typing import Literal, List
from enum import Enum

class EstiloRespuesta(Enum):
    FORMAL = "formal"
    INFORMAL = "informal"
    TECNICO = "técnico"

def crear_template_estilo(estilo: EstiloRespuesta) -> PromptTemplate:
    """
    Crea un template de prompt para un estilo específico.
    
    Args:
        estilo: Estilo de respuesta deseado
    
    Returns:
        PromptTemplate configurado
    """
    # TODO: Crear templates para cada estilo
    # Los templates deben incluir variables para: pregunta, contexto
    pass

def generar_respuesta(
    pregunta: str,
    contexto: str,
    estilo: EstiloRespuesta,
    llm
) -> str:
    """
    Genera una respuesta adaptada al estilo y contexto.
    
    Args:
        pregunta: Pregunta a responder
        contexto: Contexto adicional para la respuesta
        estilo: Estilo de respuesta
        llm: Modelo de lenguaje
    
    Returns:
        Respuesta generada
    """
    # TODO: Obtener el template según el estilo
    # TODO: Formatear el prompt con pregunta y contexto
    # TODO: Ejecutar con el LLM
    # TODO: Retornar la respuesta
    pass

def crear_template_personalizado(
    instrucciones: str,
    variables: List[str]
) -> PromptTemplate:
    """
    Crea un template personalizado con instrucciones específicas.
    
    Args:
        instrucciones: Instrucciones para el prompt
        variables: Lista de nombres de variables a incluir
    
    Returns:
        PromptTemplate personalizado
    """
    # TODO: Crear un template dinámico basado en instrucciones
    pass

# Ejemplo de uso
if __name__ == "__main__":
    llm = ChatOpenAI(temperature=0.7)
    
    pregunta = "¿Qué es LangChain?"
    contexto = "Estoy aprendiendo desarrollo de aplicaciones con IA"
    
    # Prueba con diferentes estilos
    for estilo in EstiloRespuesta:
        respuesta = generar_respuesta(pregunta, contexto, estilo, llm)
        print(f"\n[{estilo.value.upper()}]")
        print(respuesta)
        print("-" * 50)

