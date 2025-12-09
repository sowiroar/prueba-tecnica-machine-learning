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

from langchain.agents import initialize_agent, AgentType, Tool
from langchain_openai import ChatOpenAI
from langchain_community.tools import DuckDuckGoSearchRun
from langchain_community.utilities import DuckDuckGoSearchAPIWrapper
from typing import List
import re
import math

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
        # TODO: Implementar calculadora segura
        # Sugerencia: Usa eval() con restricciones o una librería como sympy
        # IMPORTANTE: Valida la entrada para evitar código malicioso
        pass
    
    return Tool(
        name="Calculadora",
        func=calcular,
        description="Úsala para realizar cálculos matemáticos. Entrada: expresión matemática como string."
    )

def crear_herramienta_busqueda():
    """
    Crea una herramienta para búsqueda web.
    
    Returns:
        Tool configurada para búsqueda, o None si no está disponible
    """
    # TODO: Implementar herramienta de búsqueda
    # Puedes usar DuckDuckGoSearchRun o SerpAPI
    # Maneja el caso donde la herramienta no esté disponible
    pass

def crear_agente(llm, herramientas: List[Tool]):
    """
    Crea un agente con las herramientas proporcionadas.
    
    Args:
        llm: Modelo de lenguaje
        herramientas: Lista de herramientas disponibles
    
    Returns:
        Agente configurado
    """
    # TODO: Crear el agente usando initialize_agent
    # Usa AgentType.ZERO_SHOT_REACT_DESCRIPTION o similar
    pass

def ejecutar_consulta(consulta: str, agente) -> str:
    """
    Ejecuta una consulta usando el agente.
    
    Args:
        consulta: Consulta del usuario
        agente: Agente configurado
    
    Returns:
        Respuesta del agente
    """
    # TODO: Ejecutar la consulta con el agente
    # TODO: Manejar errores apropiadamente
    pass

# Ejemplo de uso
if __name__ == "__main__":
    llm = ChatOpenAI(temperature=0, model_name="gpt-3.5-turbo")
    
    # Crea las herramientas
    herramientas = []
    
    calc_tool = crear_herramienta_calculadora()
    if calc_tool:
        herramientas.append(calc_tool)
    
    search_tool = crear_herramienta_busqueda()
    if search_tool:
        herramientas.append(search_tool)
    
    if not herramientas:
        print("Error: No hay herramientas disponibles")
    else:
        # Crea el agente
        agente = crear_agente(llm, herramientas)
        
        # Prueba con diferentes consultas
        consultas = [
            "¿Cuál es la capital de Francia?",
            "Calcula 15 * 23 + 100",
            "¿Cuál es la población de Colombia y cuánto es eso dividido por 2?"
        ]
        
        for consulta in consultas:
            print(f"\nConsulta: {consulta}")
            try:
                respuesta = ejecutar_consulta(consulta, agente)
                print(f"Respuesta: {respuesta}")
            except Exception as e:
                print(f"Error: {e}")
            print("-" * 50)

