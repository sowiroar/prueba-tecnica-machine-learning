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

from langchain.prompts import PromptTemplate, ChatPromptTemplate, HumanMessagePromptTemplate, SystemMessagePromptTemplate
from langchain_openai import ChatOpenAI
from langchain_community.llms import Ollama
from typing import Literal, List, Dict
from enum import Enum
import os
from dotenv import load_dotenv

load_dotenv()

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
    templates = {
        EstiloRespuesta.FORMAL: PromptTemplate(
            input_variables=["pregunta", "contexto"],
            template="""Eres un experto profesional con amplia experiencia y credenciales academicas reconocidas.

ROL:
Asistente profesional especializado en proporcionar respuestas formales, precisas y bien estructuradas.

CONTEXTO DEL USUARIO:
{contexto}

TAREA:
Responde la siguiente pregunta de manera formal, utilizando lenguaje profesional y tecnico apropiado. Mantén un tono respetuoso y academico.

RESTRICCIONES:
- Lenguaje formal y profesional
- Estructura clara con introduccion, desarrollo y conclusion
- Evitar coloquialismos o lenguaje casual
- Citar conceptos tecnicos cuando sea relevante
- Mantener objetividad y precision

PREGUNTA:
{pregunta}

RESPUESTA FORMAL:"""
        ),
        
        EstiloRespuesta.INFORMAL: PromptTemplate(
            input_variables=["pregunta", "contexto"],
            template="""Eres un amigo cercano y conocedor que explica las cosas de manera simple y accesible.

ROL:
Compañero amigable que ayuda a entender conceptos de forma clara y cercana.

CONTEXTO DEL USUARIO:
{contexto}

TAREA:
Responde la siguiente pregunta de manera informal y conversacional, como si estuvieras explicandoselo a un amigo. Usa ejemplos cotidianos y lenguaje simple.

RESTRICCIONES:
- Lenguaje casual y amigable
- Usar analogias y ejemplos de la vida diaria
- Evitar jerga tecnica excesiva
- Mantener el tono cercano pero informativo
- Puedes usar expresiones coloquiales apropiadas

PREGUNTA:
{pregunta}

RESPUESTA INFORMAL:"""
        ),
        
        EstiloRespuesta.TECNICO: PromptTemplate(
            input_variables=["pregunta", "contexto"],
            template="""Eres un ingeniero senior y arquitecto de software con profundo conocimiento tecnico.

ROL:
Especialista tecnico que proporciona respuestas detalladas con terminologia precisa y enfoque en implementacion.

CONTEXTO DEL USUARIO:
{contexto}

TAREA:
Responde la siguiente pregunta con detalle tecnico, incluyendo conceptos especificos, arquitectura, mejores practicas y consideraciones de implementacion.

RESTRICCIONES:
- Usar terminologia tecnica precisa
- Incluir detalles de implementacion cuando sea relevante
- Mencionar ventajas, desventajas y trade-offs
- Referenciar patrones de diseño o estandares cuando aplique
- Enfocarse en aspectos practicos y tecnicos

PREGUNTA:
{pregunta}

RESPUESTA TECNICA:"""
        )
    }
    
    return templates.get(estilo)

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
    
    Raises:
        ValueError: Si los parametros son invalidos
        Exception: Si hay error en la generacion
    """
    # Validar parametros de entrada
    if not pregunta or not pregunta.strip():
        raise ValueError("La pregunta no puede estar vacia")
    
    if not contexto or not contexto.strip():
        raise ValueError("El contexto no puede estar vacio")
    
    if not isinstance(estilo, EstiloRespuesta):
        raise ValueError(f"Estilo debe ser una instancia de EstiloRespuesta, recibido: {type(estilo)}")
    
    try:
        # Obtener el template segun el estilo
        template = crear_template_estilo(estilo)
        
        if template is None:
            raise ValueError(f"No se pudo crear template para el estilo: {estilo}")
        
        # Formatear el prompt con pregunta y contexto
        prompt_formateado = template.format(
            pregunta=pregunta.strip(),
            contexto=contexto.strip()
        )
        
        # Ejecutar con el LLM usando la sintaxis moderna
        respuesta = llm.invoke(prompt_formateado)
        
        # Retornar la respuesta limpia
        return respuesta.strip()
        
    except Exception as e:
        raise Exception(f"Error al generar respuesta con estilo {estilo.value}: {str(e)}")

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
    
    Raises:
        ValueError: Si los parametros son invalidos
    """
    # Validar entrada
    if not instrucciones or not instrucciones.strip():
        raise ValueError("Las instrucciones no pueden estar vacias")
    
    if not variables or len(variables) == 0:
        raise ValueError("Debe proporcionar al menos una variable")
    
    # Validar que todas las variables sean strings validos
    for var in variables:
        if not isinstance(var, str) or not var.strip():
            raise ValueError(f"Variable invalida: {var}")
    
    # Crear placeholders para las variables
    variables_str = "\n".join([f"{var.upper()}: {{{var}}}" for var in variables])
    
    # Construir el template dinamico con ingenieria de prompts
    template_str = f"""Eres un asistente especializado que sigue instrucciones precisas.

INSTRUCCIONES:
{instrucciones}

INFORMACION PROPORCIONADA:
{variables_str}

TAREA:
Procesa la informacion anterior siguiendo las instrucciones dadas. Proporciona una respuesta clara, estructurada y que cumpla exactamente con lo solicitado.

RESPUESTA:"""
    
    # Crear y retornar el PromptTemplate
    return PromptTemplate(
        input_variables=variables,
        template=template_str
    )

def ejecutar_template_personalizado(
    template: PromptTemplate,
    valores: Dict[str, str],
    llm
) -> str:
    """
    Ejecuta un template personalizado con valores especificos.
    
    Args:
        template: Template personalizado
        valores: Diccionario con valores para las variables
        llm: Modelo de lenguaje
    
    Returns:
        Respuesta generada
    """
    try:
        # Formatear el prompt con los valores
        prompt_formateado = template.format(**valores)
        
        # Ejecutar con el LLM
        respuesta = llm.invoke(prompt_formateado)
        
        return respuesta.strip()
        
    except KeyError as e:
        raise ValueError(f"Falta la variable requerida: {str(e)}")
    except Exception as e:
        raise Exception(f"Error al ejecutar template personalizado: {str(e)}")

# Ejemplo de uso
if __name__ == "__main__":
    try:
        print("Configurando modelo Ollama con gemma3n...\n")
        
        # Configurar Ollama
        llm = Ollama(
            model="gemma3n",
            temperature=0
        )
        
        pregunta = "¿Que es LangChain?"
        contexto = "Estoy aprendiendo desarrollo de aplicaciones con IA"
        
        print("="*70)
        print("DEMOSTRACION DE ESTILOS DE RESPUESTA")
        print("="*70)
        print(f"\nPregunta: {pregunta}")
        print(f"Contexto: {contexto}\n")
        
        # Prueba con diferentes estilos
        for estilo in EstiloRespuesta:
            print("\n" + "="*70)
            print(f"ESTILO: {estilo.value.upper()}")
            print("="*70)
            
            respuesta = generar_respuesta(pregunta, contexto, estilo, llm)
            print(respuesta)
            print("\n" + "-"*70)
        
        # Ejemplo de template personalizado
        print("\n\n" + "="*70)
        print("DEMOSTRACION DE TEMPLATE PERSONALIZADO")
        print("="*70 + "\n")
        
        instrucciones = """Analiza el tema proporcionado y genera:
1. Una definicion breve
2. Tres casos de uso practicos
3. Una recomendacion de cuando usarlo"""
        
        variables = ["tema", "nivel_audiencia"]
        
        template_custom = crear_template_personalizado(instrucciones, variables)
        
        valores = {
            "tema": "Retrieval Augmented Generation (RAG)",
            "nivel_audiencia": "desarrolladores intermedios"
        }
        
        print(f"Instrucciones: {instrucciones}")
        print(f"Variables: {variables}")
        print(f"Valores: {valores}\n")
        print("-"*70 + "\n")
        
        respuesta_custom = ejecutar_template_personalizado(template_custom, valores, llm)
        print("RESPUESTA:")
        print(respuesta_custom)
        
    except ValueError as e:
        print(f"Error de validacion: {e}")
    except Exception as e:
        print(f"Error: {e}")
        print("\nAsegurate de que Ollama este ejecutandose con 'ollama serve'")

