"""
EJERCICIO 5: Memoria y Conversación

OBJETIVO:
- Implementar un chatbot con memoria de conversación
- Mantener contexto entre mensajes
- Permitir preguntas de seguimiento

INSTRUCCIONES:
1. Crea un chatbot que mantenga memoria de la conversación
2. Implementa un sistema que recuerde los últimos N mensajes
3. Permite hacer preguntas de seguimiento basadas en el contexto previo

REQUISITOS:
- Usar ConversationBufferMemory o ConversationBufferWindowMemory
- Mantener al menos los últimos 5 mensajes
- El chatbot debe poder referirse a información mencionada anteriormente
- Implementar una función para limpiar la memoria si es necesario
"""

from langchain.memory import ConversationBufferMemory, ConversationBufferWindowMemory
from langchain.chains import ConversationChain
from langchain_openai import ChatOpenAI
from langchain.prompts import PromptTemplate
from typing import List, Dict

class ChatbotConMemoria:
    """
    Chatbot que mantiene memoria de la conversación.
    """
    
    def __init__(self, llm, ventana_memoria: int = 5):
        """
        Inicializa el chatbot con memoria.
        
        Args:
            llm: Modelo de lenguaje
            ventana_memoria: Número de mensajes a recordar
        """
        # TODO: Inicializar la memoria
        # TODO: Crear el prompt template para la conversación
        # TODO: Crear la cadena de conversación
        pass
    
    def enviar_mensaje(self, mensaje: str) -> str:
        """
        Envía un mensaje al chatbot y recibe una respuesta.
        
        Args:
            mensaje: Mensaje del usuario
        
        Returns:
            Respuesta del chatbot
        """
        # TODO: Procesar el mensaje usando la cadena de conversación
        # TODO: Retornar la respuesta
        pass
    
    def obtener_historial(self) -> List[Dict[str, str]]:
        """
        Obtiene el historial de la conversación.
        
        Returns:
            Lista de diccionarios con 'input' y 'output'
        """
        # TODO: Obtener y formatear el historial de la memoria
        pass
    
    def limpiar_memoria(self):
        """Limpia la memoria de la conversación."""
        # TODO: Limpiar la memoria
        pass
    
    def obtener_resumen(self) -> str:
        """
        Obtiene un resumen del contexto de la conversación.
        
        Returns:
            Resumen del contexto
        """
        # TODO: Generar un resumen del contexto actual
        pass

# Ejemplo de uso
if __name__ == "__main__":
    llm = ChatOpenAI(temperature=0.7, model_name="gpt-3.5-turbo")
    
    # Crea el chatbot
    chatbot = ChatbotConMemoria(llm, ventana_memoria=5)
    
    # Simula una conversación
    conversacion = [
        "Hola, me llamo Juan",
        "¿Cuál es mi nombre?",
        "Estoy estudiando ingeniería de sistemas",
        "¿Qué estoy estudiando?",
        "¿Recuerdas mi nombre?",
    ]
    
    print("=== Conversación con Chatbot ===\n")
    for mensaje in conversacion:
        print(f"Usuario: {mensaje}")
        respuesta = chatbot.enviar_mensaje(mensaje)
        print(f"Chatbot: {respuesta}\n")
    
    # Muestra el historial
    print("\n=== Historial de Conversación ===")
    historial = chatbot.obtener_historial()
    for i, entrada in enumerate(historial, 1):
        print(f"{i}. Usuario: {entrada.get('input', 'N/A')}")
        print(f"   Chatbot: {entrada.get('output', 'N/A')}\n")

