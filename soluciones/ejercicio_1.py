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
from langchain_community.llms import HuggingFacePipeline, Ollama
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
    try:
        modelo = "gemma3n"
        
        # Configurar Ollama con el modelo especificado
        llm = Ollama(
            model=modelo,
            temperature=0.3  # Temperatura baja para resumenes mas concisos
        )
        
        # Validar que el modelo responde correctamente
        llm.invoke("test")
        
        return llm
        
    except Exception as e:
        raise ConnectionError(f"Error al configurar el modelo Ollama: {str(e)}. Asegurate de que Ollama este ejecutandose con 'ollama serve'")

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
    # Validacion de entrada
    if texto is None:
        raise ValueError("El texto no puede ser None")
    
    if not texto.strip():
        raise ValueError("El texto no puede estar vacio")
    
    try:
        # Contar palabras del texto original
        palabras_originales = contar_palabras(texto)
        
        # Crear el prompt para el resumen con ingenieria de prompts
        prompt = f"""Eres un experto analista de contenido especializado en crear resumenes concisos y precisos.

        CONTEXTO:
        Tu tarea es procesar textos de diversa naturaleza y extraer la informacion mas relevante de forma clara y estructurada.

        TAREA:
        Analiza el siguiente texto y genera un resumen que capture las ideas principales y conceptos clave. El resumen debe ser informativo, coherente y mantener la esencia del contenido original.

        RESTRICCIONES:
        - Maximo 100 palabras
        - Mantener objetividad y precision
        - Preservar los conceptos tecnicos importantes
        - Sin opiniones personales ni interpretaciones

        FORMATO DE RESPUESTA:
        Proporciona unicamente el texto del resumen, sin introducciones como "El resumen es:" o "Este texto trata sobre:", ni comentarios adicionales.

        TEXTO A RESUMIR:
        {texto.strip()}

        RESUMEN:"""
        
        # Generar el resumen usando el modelo
        resumen = modelo.invoke(prompt)
        
        # Limpiar el resumen
        resumen = resumen.strip()
        
        # Contar palabras del resumen
        palabras_resumen = contar_palabras(resumen)
        
        # Retornar el resultado en el formato especificado
        return {
            'resumen': resumen,
            'palabras_originales': palabras_originales,
            'palabras_resumen': palabras_resumen
        }
        
    except ConnectionError as e:
        raise Exception(f"Error de conexion con el modelo: {str(e)}")
    except Exception as e:
        raise Exception(f"Error al generar el resumen: {str(e)}")

def contar_palabras(texto: str) -> int:
    """Función auxiliar para contar palabras."""
    return len(texto.split()) if texto else 0

# Ejemplo de uso
if __name__ == "__main__":
    # Prueba tu implementación aquí
    texto_ejemplo = """
    Machine learning by IBM:
    Una forma sencilla de entender la IA es como una serie de conceptos anidados o derivados que han ido surgiendo a lo largo de más de 70 años:
    Diagrama que compara distintos tipos de conceptos de machine learning en forma de cuadros anidados en tonos azulados.
    Cómo se relacionan la inteligencia artificial, el machine learning, el deep learning y la IA generativa.
    Por debajo de la IA se encuentra el machine learning, que consiste en crear modelos mediante el entrenamiento de un algoritmo para que haga predicciones o tome decisiones basadas en datos. Abarca una amplia gama de técnicas que permiten a los ordenadores aprender de los datos y hacer inferencias basadas en ellos, sin necesidad de estar explícitamente programados para tareas específicas.
    Existen muchos tipos de técnicas o algoritmos de machine learning, como regresión lineal, la regresión logística, los árboles de decisión, los bosques aleatorios, las máquinas de vectores de soporte (SVM), los k vecinos más cercanos (KNN), el clustering y otros. Cada uno de estos enfoques es adecuado para distintos tipos de problemas y datos.
    Pero uno de los tipos más populares de algoritmo de machine learning se llama redes neuronales (o redes neuronales artificiales). Las redes neuronales se modelan a partir de la estructura y función del cerebro humano. Una red neuronal consta de capas interconectadas de nodos (análogas a las neuronas) que trabajan juntas para procesar y analizar datos complejos. Las redes neuronales son adecuadas para tareas que implican identificar patrones y relaciones complejos en grandes cantidades de datos.
    La forma más simple de machine learning es el aprendizaje supervisado, que implica el uso de conjuntos de datos etiquetados para entrenar algoritmos y clasificar datos o predecir resultados con precisión. En el aprendizaje supervisado, los humanos emparejan cada ejemplo de entrenamiento con una etiqueta de output. El objetivo es que el modelo aprenda la asignación entre entradas y outputs en los datos de entrenamiento, de modo que pueda predecir las etiquetas de los datos nuevos e invisibles.
    """
    
    try:
        modelo = configurar_modelo()
        resultado = resumir_texto(texto_ejemplo, modelo)
        print("Resumen:", resultado['resumen'])
        print(f"Palabras originales: {resultado['palabras_originales']}")
        print(f"Palabras en resumen: {resultado['palabras_resumen']}")
    except Exception as e:
        print(f"Error: {e}")
