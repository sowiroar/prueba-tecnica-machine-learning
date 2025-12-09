"""
EJERCICIO 6: RAG (Retrieval Augmented Generation)

OBJETIVO:
- Implementar un sistema RAG completo
- Cargar y procesar documentos
- Crear un vector store con embeddings
- Responder preguntas citando fuentes

INSTRUCCIONES:
1. Carga al menos 3 documentos de texto
2. Crea embeddings y un vector store (usando Chroma, FAISS, o similar)
3. Implementa un sistema que pueda responder preguntas sobre los documentos
4. Incluye citas de las fuentes de donde obtuvo la información

REQUISITOS:
- Usar embeddings (OpenAI, HuggingFace, o locales)
- Crear un vector store funcional
- Implementar búsqueda de similitud
- Generar respuestas basadas en el contexto recuperado
- Citar las fuentes (documento y posición aproximada)
"""

from langchain.document_loaders import TextLoader, PyPDFLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.embeddings import OpenAIEmbeddings, HuggingFaceEmbeddings
from langchain.vectorstores import Chroma, FAISS
from langchain.chains import RetrievalQA
from langchain_openai import ChatOpenAI
from langchain.prompts import PromptTemplate
from typing import List, Dict
import os

class SistemaRAG:
    """
    Sistema RAG para responder preguntas sobre documentos.
    """
    
    def __init__(self, ruta_documentos: str, tipo_embeddings: str = "openai"):
        """
        Inicializa el sistema RAG.
        
        Args:
            ruta_documentos: Ruta a la carpeta con documentos
            tipo_embeddings: "openai" o "huggingface"
        """
        # TODO: Inicializar embeddings
        # TODO: Cargar documentos
        # TODO: Dividir documentos en chunks
        # TODO: Crear vector store
        # TODO: Crear cadena de recuperación
        pass
    
    def cargar_documentos(self, ruta: str) -> List:
        """
        Carga documentos desde una carpeta.
        
        Args:
            ruta: Ruta a la carpeta con documentos
        
        Returns:
            Lista de documentos cargados
        """
        # TODO: Cargar documentos (txt, pdf, etc.)
        # Soporta al menos .txt y .pdf
        pass
    
    def dividir_documentos(self, documentos: List, chunk_size: int = 1000, chunk_overlap: int = 200):
        """
        Divide documentos en chunks más pequeños.
        
        Args:
            documentos: Lista de documentos
            chunk_size: Tamaño de cada chunk
            chunk_overlap: Solapamiento entre chunks
        
        Returns:
            Lista de chunks
        """
        # TODO: Dividir documentos usando RecursiveCharacterTextSplitter
        pass
    
    def crear_vector_store(self, chunks: List, embeddings):
        """
        Crea un vector store con los chunks.
        
        Args:
            chunks: Lista de chunks de texto
            embeddings: Modelo de embeddings
        
        Returns:
            Vector store configurado
        """
        # TODO: Crear vector store (Chroma o FAISS)
        pass
    
    def hacer_pregunta(self, pregunta: str) -> Dict[str, any]:
        """
        Hace una pregunta al sistema RAG.
        
        Args:
            pregunta: Pregunta del usuario
        
        Returns:
            Dict con:
            - 'respuesta': Respuesta generada
            - 'fuentes': Lista de fuentes citadas
            - 'contexto': Contexto usado para generar la respuesta
        """
        # TODO: Buscar documentos relevantes
        # TODO: Generar respuesta usando el contexto
        # TODO: Extraer y formatear fuentes
        pass
    
    def formatear_respuesta_con_fuentes(self, resultado: Dict) -> str:
        """
        Formatea la respuesta incluyendo las fuentes.
        
        Args:
            resultado: Resultado de hacer_pregunta()
        
        Returns:
            String formateado con respuesta y fuentes
        """
        # TODO: Formatear respuesta de manera legible
        # Incluir citas a las fuentes
        pass

# Ejemplo de uso
if __name__ == "__main__":
    # Asegúrate de tener documentos en la carpeta documentos/
    ruta_docs = "documentos"
    
    # Crea el sistema RAG
    rag = SistemaRAG(ruta_docs, tipo_embeddings="openai")
    
    # Preguntas de ejemplo
    preguntas = [
        "¿De qué tratan los documentos?",
        "¿Cuál es el tema principal?",
        "Resume la información más importante"
    ]
    
    print("=== Sistema RAG - Preguntas y Respuestas ===\n")
    for pregunta in preguntas:
        print(f"Pregunta: {pregunta}")
        resultado = rag.hacer_pregunta(pregunta)
        respuesta_formateada = rag.formatear_respuesta_con_fuentes(resultado)
        print(respuesta_formateada)
        print("\n" + "="*50 + "\n")

