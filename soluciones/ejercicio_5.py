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
from langchain_community.llms import Ollama
from langchain.prompts import PromptTemplate
from typing import List, Dict, Optional
import os
from dotenv import load_dotenv

load_dotenv()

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
        self.llm = llm
        self.ventana_memoria = ventana_memoria
        
        # Inicializar la memoria con ventana (mantiene solo los ultimos N mensajes)
        self.memory = ConversationBufferWindowMemory(
            k=ventana_memoria,  # Numero de intercambios a recordar
            return_messages=True,
            memory_key="history"
        )
        
        # Crear el prompt template personalizado para el chatbot
        template = """Eres un asistente conversacional amigable y util que mantiene el contexto de la conversacion.

CONTEXTO:
Eres capaz de recordar informacion mencionada en mensajes anteriores y usarla para responder preguntas de seguimiento.
Siempre sé cortes, preciso y mantén un tono amigable.

HISTORIAL DE CONVERSACION:
{history}

USUARIO: {input}

ASISTENTE:"""
        
        self.prompt = PromptTemplate(
            input_variables=["history", "input"],
            template=template
        )
        
        # Crear la cadena de conversacion
        self.conversation = ConversationChain(
            llm=self.llm,
            memory=self.memory,
            prompt=self.prompt,
            verbose=False
        )
    
    def enviar_mensaje(self, mensaje: str) -> str:
        """
        Envía un mensaje al chatbot y recibe una respuesta.
        
        Args:
            mensaje: Mensaje del usuario
        
        Returns:
            Respuesta del chatbot
            
        Raises:
            ValueError: Si el mensaje esta vacio
        """
        # Validar entrada
        if not mensaje or not mensaje.strip():
            raise ValueError("El mensaje no puede estar vacio")
        
        try:
            # Procesar el mensaje usando la cadena de conversacion
            respuesta = self.conversation.predict(input=mensaje.strip())
            
            return respuesta.strip()
            
        except Exception as e:
            return f"Error al procesar el mensaje: {str(e)}"
    
    def obtener_historial(self) -> List[Dict[str, str]]:
        """
        Obtiene el historial de la conversación.
        
        Returns:
            Lista de diccionarios con 'input' y 'output'
        """
        try:
            # Obtener el historial de la memoria
            messages = self.memory.load_memory_variables({})
            
            # Si no hay mensajes, retornar lista vacia
            if not messages or 'history' not in messages:
                return []
            
            # Formatear el historial
            historial = []
            history_messages = messages['history']
            
            # Procesar por pares (usuario, asistente)
            for i in range(0, len(history_messages), 2):
                if i + 1 < len(history_messages):
                    entrada = {
                        'input': history_messages[i].content,
                        'output': history_messages[i + 1].content
                    }
                    historial.append(entrada)
            
            return historial
            
        except Exception as e:
            print(f"Error al obtener historial: {e}")
            return []
    
    def limpiar_memoria(self):
        """Limpia la memoria de la conversación."""
        try:
            self.memory.clear()
            print("Memoria limpiada exitosamente")
        except Exception as e:
            print(f"Error al limpiar memoria: {e}")
    
    def obtener_resumen(self) -> str:
        """
        Obtiene un resumen del contexto de la conversación.
        
        Returns:
            Resumen del contexto
        """
        try:
            historial = self.obtener_historial()
            
            if not historial:
                return "No hay conversacion para resumir"
            
            # Crear resumen simple basado en el historial
            num_mensajes = len(historial)
            temas_mencionados = []
            
            # Extraer informacion basica
            for entrada in historial:
                input_text = entrada.get('input', '')
                # Buscar patrones comunes como nombres, estudios, etc.
                if 'llamo' in input_text.lower() or 'nombre' in input_text.lower():
                    temas_mencionados.append("presentacion personal")
                elif 'estudiando' in input_text.lower() or 'estudio' in input_text.lower():
                    temas_mencionados.append("informacion academica")
            
            resumen = f"""Resumen de la conversacion:
- Total de mensajes intercambiados: {num_mensajes}
- Ventana de memoria activa: ultimos {self.ventana_memoria} mensajes
- Temas abordados: {', '.join(set(temas_mencionados)) if temas_mencionados else 'conversacion general'}
"""
            
            return resumen
            
        except Exception as e:
            return f"Error al generar resumen: {str(e)}"

# Ejemplo de uso
if __name__ == "__main__":
    try:
        print("Configurando chatbot con Ollama gemma3n...\n")
        
        # Configurar Ollama con temperatura moderada para conversacion natural
        llm = Ollama(
            model="gemma3n",
            temperature=0.5
        )
        
        # Crea el chatbot con ventana de memoria de 5 mensajes
        chatbot = ChatbotConMemoria(llm, ventana_memoria=5)
        
        print("="*70)
        print("CHATBOT CON MEMORIA - Demo Interactiva")
        print("="*70)
        print("El chatbot mantendra los ultimos 5 mensajes en memoria")
        print("Comandos especiales:")
        print("  - 'historial': muestra el historial de conversacion")
        print("  - 'resumen': muestra un resumen de la conversacion")
        print("  - 'limpiar': limpia la memoria")
        print("  - 'salir': termina el programa")
        print("="*70 + "\n")
        
        # Simula una conversación predefinida
        conversacion_demo = [
            "Hola, me llamo Juan",
            "Cual es mi nombre?",
            "Estoy estudiando ingenieria de sistemas",
            "Que estoy estudiando?",
            "Recuerdas mi nombre?",
        ]
        
        print("### MODO DEMO: Conversacion predefinida ###\n")
        
        for mensaje in conversacion_demo:
            print(f"\nUsuario: {mensaje}")
            respuesta = chatbot.enviar_mensaje(mensaje)
            print(f"Chatbot: {respuesta}")
            print("-" * 70)
        
        # Muestra el historial
        print("\n" + "="*70)
        print("HISTORIAL DE CONVERSACION")
        print("="*70)
        historial = chatbot.obtener_historial()
        for i, entrada in enumerate(historial, 1):
            print(f"\n[{i}]")
            print(f"Usuario: {entrada.get('input', 'N/A')}")
            print(f"Chatbot: {entrada.get('output', 'N/A')}")
        
        # Muestra el resumen
        print("\n" + "="*70)
        print("RESUMEN DE CONVERSACION")
        print("="*70)
        print(chatbot.obtener_resumen())
        
        # Modo interactivo
        print("\n" + "="*70)
        print("### MODO INTERACTIVO ###")
        print("="*70)
        print("Ahora puedes conversar libremente con el chatbot")
        print("(Escribe 'salir' para terminar)\n")
        
        while True:
            try:
                mensaje_usuario = input("\nTu: ").strip()
                
                if not mensaje_usuario:
                    continue
                
                if mensaje_usuario.lower() == 'salir':
                    print("\nGracias por usar el chatbot. Hasta luego!")
                    break
                elif mensaje_usuario.lower() == 'historial':
                    print("\n--- Historial ---")
                    hist = chatbot.obtener_historial()
                    for i, h in enumerate(hist, 1):
                        print(f"{i}. U: {h['input']}")
                        print(f"   C: {h['output']}")
                    continue
                elif mensaje_usuario.lower() == 'resumen':
                    print("\n--- Resumen ---")
                    print(chatbot.obtener_resumen())
                    continue
                elif mensaje_usuario.lower() == 'limpiar':
                    chatbot.limpiar_memoria()
                    continue
                
                respuesta = chatbot.enviar_mensaje(mensaje_usuario)
                print(f"\nChatbot: {respuesta}")
                
            except KeyboardInterrupt:
                print("\n\nInterrumpido por el usuario. Hasta luego!")
                break
            except Exception as e:
                print(f"\nError: {e}")
        
    except Exception as e:
        print(f"Error al inicializar el chatbot: {e}")
        print("\nAsegurate de que Ollama este ejecutandose con 'ollama serve'")

