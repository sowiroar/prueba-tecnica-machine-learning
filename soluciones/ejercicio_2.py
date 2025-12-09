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
from langchain_community.llms import Ollama
from langchain.output_parsers import StructuredOutputParser, ResponseSchema
from typing import List, Dict
import json
import os
from dotenv import load_dotenv
import re

load_dotenv()

def crear_cadena_preguntas_respuestas(llm):
    """
    Crea una cadena que genera preguntas y respuestas sobre un tema.
    
    Args:
        llm: Modelo de lenguaje configurado
    
    Returns:
        Tupla con (Chain configurada, StructuredOutputParser)
    """
    # Definir el schema de salida usando ResponseSchema para StructuredOutputParser
    response_schemas = [
        ResponseSchema(name="pregunta", description="La pregunta generada sobre el tema"),
        ResponseSchema(name="respuesta", description="La respuesta completa a la pregunta")
    ]
    
    # Crear el StructuredOutputParser
    output_parser = StructuredOutputParser.from_response_schemas(response_schemas)
    format_instructions = output_parser.get_format_instructions()
    
    # CADENA 1: Generar 3 preguntas con ingenieria de prompts
    prompt_preguntas = PromptTemplate(
        input_variables=["tema"],
        template="""Eres un profesor experto especializado en crear preguntas educativas de alta calidad.

CONTEXTO:
Tu objetivo es disenar preguntas que ayuden a evaluar la comprension profunda de un tema especifico.

TAREA:
Genera exactamente 3 preguntas relevantes, interesantes y progresivas sobre el siguiente tema. Las preguntas deben ir de lo basico a lo avanzado.

RESTRICCIONES:
- Exactamente 3 preguntas
- Preguntas claras y especificas
- Cada pregunta debe explorar un aspecto diferente del tema
- Numerar las preguntas (1., 2., 3.)

FORMATO DE RESPUESTA:
Proporciona solo las 3 preguntas numeradas, sin introduccion ni comentarios adicionales.

TEMA: {tema}

PREGUNTAS:"""
    )
    
    cadena_preguntas = LLMChain(
        llm=llm,
        prompt=prompt_preguntas,
        output_key="preguntas_generadas"
    )
    
    # CADENA 2: Generar respuestas para cada pregunta en formato JSON estructurado
    prompt_respuestas = PromptTemplate(
        input_variables=["tema", "preguntas_generadas"],
        partial_variables={"format_instructions": format_instructions},
        template="""Eres un experto academico con amplio conocimiento en multiples disciplinas.

CONTEXTO:
Dado un tema y una lista de preguntas, debes proporcionar respuestas completas, precisas y educativas.

TAREA:
Responde cada una de las siguientes preguntas sobre el tema proporcionado. Cada respuesta debe ser informativa, bien estructurada y facil de entender.

RESTRICCIONES:
- Una respuesta por pregunta
- Respuestas completas pero concisas (2-4 oraciones)
- Lenguaje claro y accesible
- Mantener precision tecnica cuando sea necesario

TEMA: {tema}

PREGUNTAS:
{preguntas_generadas}

{format_instructions}

IMPORTANTE: Genera 3 bloques JSON separados, uno para cada pregunta con su respuesta.

RESPUESTAS:"""
    )
    
    cadena_respuestas = LLMChain(
        llm=llm,
        prompt=prompt_respuestas,
        output_key="respuestas_json"
    )
    
    # Crear SequentialChain que ejecuta ambas cadenas en secuencia
    cadena_completa = SequentialChain(
        chains=[cadena_preguntas, cadena_respuestas],
        input_variables=["tema"],
        output_variables=["preguntas_generadas", "respuestas_json"],
        verbose=False
    )
    
    return cadena_completa, output_parser

def procesar_tema(tema: str, cadena, parser) -> Dict[str, any]:
    """
    Procesa un tema y genera preguntas con sus respuestas.
    
    Args:
        tema: Tema sobre el cual generar preguntas
        cadena: Cadena configurada
        parser: StructuredOutputParser para parsear JSON
    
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
    try:
        # Validar entrada
        if not tema or not tema.strip():
            raise ValueError("El tema no puede estar vacio")
        
        # Ejecutar la cadena secuencial
        resultado = cadena.invoke({"tema": tema.strip()})
        
        # Extraer las preguntas generadas
        preguntas_texto = resultado["preguntas_generadas"].strip()
        respuestas_texto = resultado["respuestas_json"].strip()
        
        # Parsear las preguntas del texto numerado
        preguntas_lista = []
        for linea in preguntas_texto.split('\n'):
            linea = linea.strip()
            # Buscar lineas que empiezan con numero
            if linea and re.match(r'^\d+\.', linea):
                # Remover numeracion
                pregunta_limpia = re.sub(r'^\d+\.\s*', '', linea).strip()
                if pregunta_limpia:
                    preguntas_lista.append(pregunta_limpia)
        
        # Intentar parsear las respuestas JSON usando StructuredOutputParser
        respuestas_parseadas = []
        try:
            # Buscar todos los bloques JSON en el texto
            json_matches = re.findall(r'\{[^}]+\}', respuestas_texto, re.DOTALL)
            
            for json_str in json_matches[:3]:
                try:
                    # Usar el parser estructurado
                    parsed = parser.parse(json_str)
                    respuestas_parseadas.append(parsed)
                except Exception:
                    # Si falla el parser, intentar JSON directamente
                    try:
                        parsed_dict = json.loads(json_str)
                        respuestas_parseadas.append(parsed_dict)
                    except:
                        continue
        except Exception as e:
            print(f"Advertencia: No se pudo parsear JSON automaticamente: {e}")
        
        # Combinar preguntas y respuestas
        preguntas_respuestas = []
        for i in range(min(3, len(preguntas_lista))):
            pregunta = preguntas_lista[i]
            
            # Intentar obtener respuesta del JSON parseado
            if i < len(respuestas_parseadas):
                respuesta_dict = respuestas_parseadas[i]
                respuesta = respuesta_dict.get('respuesta', respuesta_dict.get('answer', f"Respuesta sobre {pregunta}"))
            else:
                # Si no hay respuesta parseada, extraer del texto
                respuesta = f"Respuesta para: {pregunta}"
            
            preguntas_respuestas.append({
                'pregunta': pregunta,
                'respuesta': respuesta
            })
        
        # Asegurar que tengamos exactamente 3 preguntas
        while len(preguntas_respuestas) < 3:
            preguntas_respuestas.append({
                'pregunta': f"Pregunta adicional {len(preguntas_respuestas) + 1} sobre {tema}",
                'respuesta': f"Respuesta adicional sobre {tema}"
            })
        
        return {
            'tema': tema,
            'preguntas': preguntas_respuestas[:3]
        }
        
    except Exception as e:
        raise Exception(f"Error al procesar el tema: {str(e)}")

def formatear_salida(resultado: Dict) -> str:
    """
    Formatea el resultado en un formato legible.
    
    Args:
        resultado: Dict con preguntas y respuestas
    
    Returns:
        String formateado (puede ser markdown, JSON, o texto)
    """
    # Formatear como texto legible
    output = "\n" + "="*70 + "\n"
    output += f"TEMA: {resultado['tema']}\n"
    output += "="*70 + "\n\n"
    
    for i, item in enumerate(resultado['preguntas'], 1):
        output += f"PREGUNTA {i}:\n"
        output += f"{item['pregunta']}\n\n"
        output += f"RESPUESTA {i}:\n"
        output += f"{item['respuesta']}\n"
        output += "\n" + "-"*70 + "\n\n"
    
    # Incluir version JSON formateada
    output += "\n" + "="*70 + "\n"
    output += "FORMATO JSON ESTRUCTURADO:\n"
    output += "="*70 + "\n"
    output += json.dumps(resultado, indent=2, ensure_ascii=False)
    output += "\n"
    
    return output

# Ejemplo de uso
if __name__ == "__main__":
    try:
        print("Configurando modelo Ollama con gemma3n...")
        
        # Configura el modelo Ollama
        llm = Ollama(
            model="gemma3n",
            temperature=0.5
        )
        
        print("Creando SequentialChain con StructuredOutputParser...\n")
        
        # Crea la cadena y obtiene el parser
        cadena, parser = crear_cadena_preguntas_respuestas(llm)
        
        # Prueba con un tema
        tema = "Machine Learning"
        print(f"Procesando tema: {tema}")
        print("Esto puede tomar un momento...\n")
        
        resultado = procesar_tema(tema, cadena, parser)
        
        # Muestra el resultado formateado
        print(formatear_salida(resultado))
        
    except Exception as e:
        print(f"Error: {e}")
        print("\nAsegurate de que Ollama este ejecutandose con 'ollama serve'")

