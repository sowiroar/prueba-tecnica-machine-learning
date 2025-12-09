"""
EJERCICIO 4: Agentes y Herramientas

OBJETIVO:
- Crear un agente con herramientas
- Integrar búsqueda web y calculadora
- Manejar casos donde herramientas no estén disponibles

INSTRUCCIONES:
1. Crea herramientas para búsqueda web y cálculo matemático
2. Implementa un agente que pueda usar estas herramientas
3. El agente debe decidir cuándo usar cada herramienta
4. Maneja errores cuando las herramientas no estén disponibles

REQUISITOS:
- Usar LangChain Agents (initialize_agent o create_react_agent)
- Al menos 2 herramientas: búsqueda web y calculadora
- El agente debe poder combinar herramientas
- Implementar fallback cuando una herramienta falle
"""

from langchain.agents import initialize_agent, AgentType, Tool, create_react_agent, AgentExecutor
from langchain_openai import ChatOpenAI
from langchain_community.llms import Ollama
from langchain_community.tools.tavily_search import TavilySearchResults
from langchain.prompts import PromptTemplate
from typing import List, Optional
import re
import math
import operator
import os
from dotenv import load_dotenv

load_dotenv()

def crear_herramienta_calculadora():
    """
    Crea una herramienta para realizar cálculos matemáticos.
    
    Returns:
        Tool configurada para cálculos
    """
    def calcular(expresion: str) -> str:
        """
        Evalúa una expresión matemática de forma segura.
        
        Args:
            expresion: Expresión matemática (ej: "2 + 2", "sqrt(16)")
        
        Returns:
            Resultado del cálculo o mensaje de error
        """
        try:
            # Limpiar la expresion
            expresion = expresion.strip()
            
            # Validar que solo contenga caracteres seguros
            # Permitir: numeros, operadores basicos, parentesis, espacios, funciones matematicas basicas
            patron_seguro = r'^[0-9+\-*/().\s]+$'
            
            # Reemplazar nombres de funciones comunes por sus equivalentes de math
            expresion_procesada = expresion.lower()
            expresion_procesada = expresion_procesada.replace('sqrt', 'math.sqrt')
            expresion_procesada = expresion_procesada.replace('pow', 'math.pow')
            expresion_procesada = expresion_procesada.replace('sin', 'math.sin')
            expresion_procesada = expresion_procesada.replace('cos', 'math.cos')
            expresion_procesada = expresion_procesada.replace('tan', 'math.tan')
            expresion_procesada = expresion_procesada.replace('log', 'math.log')
            expresion_procesada = expresion_procesada.replace('pi', 'math.pi')
            expresion_procesada = expresion_procesada.replace('e', 'math.e')
            
            # Namespace seguro con solo operaciones matematicas permitidas
            namespace_seguro = {
                '__builtins__': {},
                'math': math,
                'abs': abs,
                'round': round,
                'min': min,
                'max': max,
            }
            
            # Evaluar la expresion de forma segura
            resultado = eval(expresion_procesada, namespace_seguro)
            
            # Formatear el resultado
            if isinstance(resultado, float):
                # Redondear a 6 decimales para evitar imprecisiones de punto flotante
                resultado = round(resultado, 6)
            
            return f"El resultado es: {resultado}"
            
        except ZeroDivisionError:
            return "Error: Division por cero no permitida"
        except ValueError as e:
            return f"Error de valor: {str(e)}"
        except SyntaxError:
            return "Error: Expresion matematica invalida"
        except Exception as e:
            return f"Error al calcular: {str(e)}"
    
    return Tool(
        name="Calculadora",
        func=calcular,
        description="""Util para realizar calculos matematicos y operaciones aritmeticas.
Entrada: una expresion matematica como string (ejemplos: '2 + 2', '15 * 23 + 100', 'sqrt(16)', '10 / 2').
Soporta operaciones basicas (+, -, *, /), parentesis y funciones como sqrt, pow, sin, cos."""
    )

def crear_herramienta_busqueda() -> Optional[Tool]:
    """
    Crea una herramienta para búsqueda web usando Tavily.
    
    Returns:
        Tool configurada para búsqueda, o None si no está disponible
    """
    try:        
        # Crear la herramienta de busqueda Tavily
        search = TavilySearchResults(max_results=3)
        
        def buscar_wrapper(query: str) -> str:
            """
            Wrapper para busqueda con Tavily y manejo de errores.
            """
            try:
                if not query or not query.strip():
                    return "Error: La consulta de busqueda no puede estar vacia"
                
                # Ejecutar busqueda con Tavily
                resultados = search.invoke(query.strip())
                
                # Formatear los resultados de manera legible
                respuesta = ""
                for i, resultado in enumerate(resultados, 1):
                    contenido = resultado.get('content', '')
                    url = resultado.get('url', '')
                    
                    # Limitar cada resultado a 200 caracteres
                    if len(contenido) > 200:
                        contenido = contenido[:200] + "..."
                    
                    respuesta += f"\nResultado {i}:\n{contenido}\nFuente: {url}\n"
                
                return respuesta.strip()
                
            except Exception as e:
                return f"Error al realizar la busqueda: {str(e)}. Verifica que tengas configurada la API key de Tavily."
        
        return Tool(
            name="BusquedaWeb",
            func=buscar_wrapper,
            description="""Util para buscar informacion actualizada en internet usando Tavily Search.
Usa esta herramienta cuando necesites encontrar informacion sobre eventos actuales, hechos, noticias, o datos que no conoces.
Entrada: una pregunta o termino de busqueda como string.
Retorna: informacion relevante encontrada en la web con sus fuentes."""
        )
        
    except ImportError:
        print("Advertencia: No se pudo importar TavilySearchResults. Instala con: pip install tavily-python")
        print("Advertencia: La herramienta de busqueda no estara disponible.")
        return None
    except Exception as e:
        print(f"Advertencia: Error al crear herramienta de busqueda: {e}")
        print("Asegurate de tener TAVILY_API_KEY configurada en tu archivo .env")
        return None

def crear_agente(llm, herramientas: List[Tool]):
    """
    Crea un agente con las herramientas proporcionadas.
    
    Args:
        llm: Modelo de lenguaje
        herramientas: Lista de herramientas disponibles
    
    Returns:
        Agente configurado
    
    Raises:
        ValueError: Si no hay herramientas disponibles
    """
    if not herramientas or len(herramientas) == 0:
        raise ValueError("Debe proporcionar al menos una herramienta para crear el agente")
    
    try:
        # Crear el agente usando initialize_agent con ZERO_SHOT_REACT_DESCRIPTION
        # Este tipo de agente decide que herramienta usar basado en las descripciones
        agente = initialize_agent(
            tools=herramientas,
            llm=llm,
            agent=AgentType.ZERO_SHOT_REACT_DESCRIPTION,
            verbose=True,
            max_iterations=5,
            early_stopping_method="generate",
            handle_parsing_errors=True
        )
        
        return agente
        
    except Exception as e:
        raise Exception(f"Error al crear el agente: {str(e)}")

def ejecutar_consulta(consulta: str, agente) -> str:
    """
    Ejecuta una consulta usando el agente.
    
    Args:
        consulta: Consulta del usuario
        agente: Agente configurado
    
    Returns:
        Respuesta del agente
    
    Raises:
        ValueError: Si la consulta esta vacia
    """
    if not consulta or not consulta.strip():
        raise ValueError("La consulta no puede estar vacia")
    
    try:
        # Ejecutar la consulta con el agente
        respuesta = agente.run(consulta.strip())
        
        return respuesta.strip()
        
    except ValueError as e:
        # Errores de parsing del agente
        return f"Error al procesar la consulta: {str(e)}. Intenta reformular tu pregunta."
    except Exception as e:
        # Otros errores
        return f"Error al ejecutar la consulta: {str(e)}"

# Ejemplo de uso
if __name__ == "__main__":
    try:
        print("Configurando modelo Ollama con gemma3n...\n")
        
        # Configurar Ollama con temperatura baja para mayor precision
        llm = Ollama(
            model="gemma3n",
            temperature=0.1
        )
        
        print("Creando herramientas...")
        
        # Crea las herramientas
        herramientas = []
        
        # Herramienta de calculadora
        calc_tool = crear_herramienta_calculadora()
        if calc_tool:
            herramientas.append(calc_tool)
            print("- Calculadora: OK")
        
        # Herramienta de busqueda web
        search_tool = crear_herramienta_busqueda()
        if search_tool:
            herramientas.append(search_tool)
            print("- Busqueda Web: OK")
        else:
            print("- Busqueda Web: No disponible (continuando sin ella)")
        
        if not herramientas:
            print("\nError: No hay herramientas disponibles")
        else:
            print(f"\nTotal de herramientas disponibles: {len(herramientas)}")
            print("\nCreando agente ZERO_SHOT_REACT...\n")
            
            # Crea el agente
            agente = crear_agente(llm, herramientas)
            
            print("="*70)
            print("AGENTE LISTO - Probando con diferentes consultas")
            print("="*70)
            
            # Prueba con diferentes consultas
            consultas = [
                "Calcula 15 * 23 + 100",
                "Cuanto es la raiz cuadrada de 144?",
                "Calcula (25 + 15) * 2 - 10",
            ]
            
            # Si hay busqueda disponible, agregar consultas de busqueda
            if search_tool:
                consultas.extend([
                    "Cual es la capital de Francia?",
                    "Busca informacion sobre LangChain y dime que es"
                ])
            
            for i, consulta in enumerate(consultas, 1):
                print(f"\n{'='*70}")
                print(f"CONSULTA {i}: {consulta}")
                print("="*70)
                
                try:
                    respuesta = ejecutar_consulta(consulta, agente)
                    print(f"\nRESPUESTA FINAL: {respuesta}")
                except Exception as e:
                    print(f"\nError: {e}")
                
                print("-" * 70)
            
            print("\n" + "="*70)
            print("DEMOSTRACION COMPLETADA")
            print("="*70)
            
    except ValueError as e:
        print(f"Error de validacion: {e}")
    except Exception as e:
        print(f"Error: {e}")
        print("\nAsegurate de que Ollama este ejecutandose con 'ollama serve'")

