"""
EJERCICIO 1: Configuración Básica de LangChain

OBJETIVO:
- Configurar LangChain con un modelo de lenguaje
- Implementar una función de resumen de texto
- Manejar errores básicos

INSTRUCCIONES:
1. Completa la función `configurar_modelo()` para inicializar un LLM
2. Implementa la función `resumir_texto()` que reciba un texto y devuelva un resumen
3. Agrega manejo de errores para:
   - API no disponible
   - Texto vacío o None
   - Errores de conexión

REQUISITOS:
- Usar LangChain para interactuar con el modelo
- El resumen debe ser máximo 100 palabras
- Debe retornar un diccionario con: {'resumen': str, 'palabras_originales': int, 'palabras_resumen': int}
"""

from langchain.llms import BaseLLM
from langchain_openai import ChatOpenAI
from langchain_community.llms import HuggingFacePipeline
from typing import Dict, Optional
import os
from dotenv import load_dotenv

load_dotenv()

def configurar_modelo():
    """
    Configura y retorna un modelo de lenguaje.
    
    Puedes usar:
    - OpenAI: ChatOpenAI
    - HuggingFace: HuggingFacePipeline
    - Modelos locales
    
    Returns:
        BaseLLM: Modelo configurado
    """
    # TODO: Implementar la configuración del modelo
    # Sugerencia: Usa variables de entorno para la API key
    pass

def resumir_texto(texto: str, modelo: BaseLLM) -> Dict[str, any]:
    """
    Resume un texto usando el modelo proporcionado.
    
    Args:
        texto: Texto a resumir
        modelo: Modelo de lenguaje configurado
    
    Returns:
        Dict con 'resumen', 'palabras_originales', 'palabras_resumen'
    
    Raises:
        ValueError: Si el texto está vacío o es None
        Exception: Si hay error al comunicarse con el modelo
    """
    # TODO: Implementar la función de resumen
    # TODO: Agregar validación de entrada
    # TODO: Agregar manejo de errores
    pass

def contar_palabras(texto: str) -> int:
    """Función auxiliar para contar palabras."""
    return len(texto.split()) if texto else 0

# Ejemplo de uso
if __name__ == "__main__":
    # Prueba tu implementación aquí
    texto_ejemplo = """
    La inteligencia artificial es una rama de la informática que busca crear 
    sistemas capaces de realizar tareas que normalmente requieren inteligencia humana. 
    Estos sistemas pueden aprender, razonar y tomar decisiones basadas en datos. 
    El machine learning es un subcampo de la IA que permite a las máquinas aprender 
    de la experiencia sin ser programadas explícitamente para cada tarea.
    """
    
    try:
        modelo = configurar_modelo()
        resultado = resumir_texto(texto_ejemplo, modelo)
        print("Resumen:", resultado['resumen'])
        print(f"Palabras originales: {resultado['palabras_originales']}")
        print(f"Palabras en resumen: {resultado['palabras_resumen']}")
    except Exception as e:
        print(f"Error: {e}")

