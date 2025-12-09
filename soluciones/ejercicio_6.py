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

from langchain_community.document_loaders import TextLoader, DirectoryLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.embeddings import OllamaEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_community.llms import Ollama
from langchain.chains import RetrievalQA
from langchain.prompts import PromptTemplate
from typing import List, Dict, Optional
import os
from dotenv import load_dotenv

load_dotenv()

class SistemaRAG:
    """
    Sistema RAG para responder preguntas sobre documentos.
    """
    
    def __init__(self, ruta_documentos: str, modelo_llm: str = "gemma3n", modelo_embedding: str = "gemma3n"):
        """
        Inicializa el sistema RAG.
        
        Args:
            ruta_documentos: Ruta a la carpeta con documentos
            modelo_llm: Modelo de Ollama para generacion de respuestas
            modelo_embedding: Modelo de Ollama para embeddings
        """
        print(f"Inicializando Sistema RAG con Ollama...")
        print(f"Modelo LLM: {modelo_llm}")
        print(f"Modelo Embeddings: {modelo_embedding}\n")
        
        # Inicializar el LLM con Ollama
        self.llm = Ollama(
            model=modelo_llm,
            temperature=0.3  # Baja temperatura para respuestas mas precisas basadas en documentos
        )
        
        # Inicializar embeddings con Ollama
        print("Configurando embeddings con Ollama...")
        self.embeddings = OllamaEmbeddings(
            model=modelo_embedding
        )
        
        # Cargar y procesar documentos
        print(f"Cargando documentos desde {ruta_documentos}...")
        documentos = self.cargar_documentos(ruta_documentos)
        print(f"Documentos cargados: {len(documentos)}\n")
        
        # Dividir en chunks
        print("Dividiendo documentos en chunks...")
        self.chunks = self.dividir_documentos(documentos, chunk_size=500, chunk_overlap=50)
        print(f"Total de chunks: {len(self.chunks)}\n")
        
        # Crear vector store
        print("Creando vector store con FAISS...")
        self.vectorstore = self.crear_vector_store(self.chunks, self.embeddings)
        print("Vector store creado exitosamente\n")
        
        # Crear prompt template personalizado para citar fuentes
        prompt_template = """Eres un asistente experto que responde preguntas basandose UNICAMENTE en el contexto proporcionado.

INSTRUCCIONES:
- Responde la pregunta usando SOLO la informacion del contexto
- Si la informacion no esta en el contexto, di "No encuentro esa informacion en los documentos"
- SIEMPRE cita las fuentes mencionando el nombre del documento
- Se preciso y conciso
- Usa un tono profesional

CONTEXTO:
{context}

PREGUNTA: {question}

RESPUESTA (incluyendo citas a los documentos):"""
        
        self.prompt = PromptTemplate(
            template=prompt_template,
            input_variables=["context", "question"]
        )
        
        # Crear cadena de recuperacion
        print("Configurando cadena de recuperacion...")
        self.qa_chain = RetrievalQA.from_chain_type(
            llm=self.llm,
            chain_type="stuff",  # Concatena todos los documentos
            retriever=self.vectorstore.as_retriever(
                search_kwargs={"k": 3}  # Recuperar top 3 chunks mas relevantes
            ),
            return_source_documents=True,
            chain_type_kwargs={"prompt": self.prompt}
        )
        print("Sistema RAG listo para usar\n")
        print("="*70)
    
    def cargar_documentos(self, ruta: str) -> List:
        """
        Carga documentos desde una carpeta.
        
        Args:
            ruta: Ruta a la carpeta con documentos
        
        Returns:
            Lista de documentos cargados
            
        Raises:
            ValueError: Si la ruta no existe o no hay documentos
        """
        if not os.path.exists(ruta):
            raise ValueError(f"La ruta {ruta} no existe")
        
        documentos = []
        
        try:
            # Cargar archivos .txt
            loader = DirectoryLoader(
                ruta,
                glob="**/*.txt",
                loader_cls=TextLoader,
                loader_kwargs={'encoding': 'utf-8'}
            )
            docs_txt = loader.load()
            documentos.extend(docs_txt)
            
            if not documentos:
                raise ValueError(f"No se encontraron documentos .txt en {ruta}")
            
            # Agregar metadata adicional
            for doc in documentos:
                # Extraer nombre del archivo
                doc.metadata['nombre_archivo'] = os.path.basename(doc.metadata.get('source', 'desconocido'))
            
            return documentos
            
        except Exception as e:
            raise ValueError(f"Error al cargar documentos: {str(e)}")
    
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
        # RecursiveCharacterTextSplitter divide por separadores jerarquicos
        # Intenta mantener parrafos y oraciones juntos cuando es posible
        text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=chunk_size,
            chunk_overlap=chunk_overlap,
            length_function=len,
            separators=["\n\n", "\n", ". ", " ", ""]  # Separadores en orden de preferencia
        )
        
        chunks = text_splitter.split_documents(documentos)
        
        # Agregar metadata de posicion para mejor citacion
        for i, chunk in enumerate(chunks):
            chunk.metadata['chunk_id'] = i
        
        return chunks
    
    def crear_vector_store(self, chunks: List, embeddings):
        """
        Crea un vector store con los chunks.
        
        Args:
            chunks: Lista de chunks de texto
            embeddings: Modelo de embeddings
        
        Returns:
            Vector store configurado
        """
        try:
            # FAISS es rapido y eficiente para busquedas de similitud
            # No requiere servidor externo, funciona en memoria
            vectorstore = FAISS.from_documents(
                documents=chunks,
                embedding=embeddings
            )
            
            return vectorstore
            
        except Exception as e:
            raise RuntimeError(f"Error al crear vector store: {str(e)}")
    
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
        
        Raises:
            ValueError: Si la pregunta esta vacia
        """
        if not pregunta or not pregunta.strip():
            raise ValueError("La pregunta no puede estar vacia")
        
        try:
            # Ejecutar la cadena de recuperacion
            resultado = self.qa_chain.invoke({"query": pregunta})
            
            # Extraer respuesta
            respuesta = resultado.get('result', 'No se pudo generar respuesta')
            
            # Extraer documentos fuente
            source_docs = resultado.get('source_documents', [])
            
            # Formatear fuentes con informacion relevante
            fuentes = []
            for doc in source_docs:
                fuente = {
                    'documento': doc.metadata.get('nombre_archivo', 'desconocido'),
                    'chunk_id': doc.metadata.get('chunk_id', 'N/A'),
                    'contenido': doc.page_content[:200] + '...' if len(doc.page_content) > 200 else doc.page_content
                }
                fuentes.append(fuente)
            
            # Extraer contexto completo
            contexto = "\n\n".join([doc.page_content for doc in source_docs])
            
            return {
                'respuesta': respuesta.strip(),
                'fuentes': fuentes,
                'contexto': contexto,
                'num_fuentes': len(fuentes)
            }
            
        except Exception as e:
            return {
                'respuesta': f"Error al procesar la pregunta: {str(e)}",
                'fuentes': [],
                'contexto': '',
                'num_fuentes': 0
            }
    
    def formatear_respuesta_con_fuentes(self, resultado: Dict) -> str:
        """
        Formatea la respuesta incluyendo las fuentes.
        
        Args:
            resultado: Resultado de hacer_pregunta()
        
        Returns:
            String formateado con respuesta y fuentes
        """
        output = []
        
        # Agregar respuesta
        output.append("RESPUESTA:")
        output.append(resultado.get('respuesta', 'Sin respuesta'))
        output.append("")
        
        # Agregar fuentes si existen
        fuentes = resultado.get('fuentes', [])
        if fuentes:
            output.append("="*70)
            output.append(f"FUENTES CONSULTADAS ({len(fuentes)} documentos):")
            output.append("="*70)
            
            for i, fuente in enumerate(fuentes, 1):
                output.append(f"\n[{i}] Documento: {fuente.get('documento', 'desconocido')}")
                output.append(f"    Chunk ID: {fuente.get('chunk_id', 'N/A')}")
                output.append(f"    Extracto: {fuente.get('contenido', 'N/A')}")
        else:
            output.append("\n[Sin fuentes disponibles]")
        
        return "\n".join(output)

# Ejemplo de uso
if __name__ == "__main__":
    try:
        print("="*70)
        print("SISTEMA RAG - Retrieval Augmented Generation")
        print("="*70)
        print("\nConfiguración:")
        print("- LLM: Ollama gemma3n")
        print("- Embeddings: Ollama gemma3n")
        print("- Vector Store: FAISS")
        print("- Documentos: carpeta 'documentos/'")
        print("="*70 + "\n")
        
        # Ruta a los documentos
        ruta_docs = "../documentos"
        
        # Verificar si existe la ruta
        if not os.path.exists(ruta_docs):
            ruta_docs = "documentos"  # Intentar ruta alternativa
        
        if not os.path.exists(ruta_docs):
            print(f"Error: No se encuentra la carpeta de documentos")
            print(f"Asegurate de tener documentos en la carpeta 'documentos/'")
            exit(1)
        
        # Crea el sistema RAG con Ollama
        rag = SistemaRAG(
            ruta_documentos=ruta_docs,
            modelo_llm="gemma3n",
            modelo_embedding="embeddinggemma"
        )
        
        # Preguntas de ejemplo sobre los documentos de LangChain
        preguntas = [
            "¿Que es LangChain y para que sirve?",
            "¿Como funcionan los embeddings en el contexto de RAG?",
            "¿Que son los agentes en LangChain y como funcionan?",
            "¿Cuales son las bases de datos vectoriales mencionadas?",
            "¿Que es el patron ReAct en agentes?"
        ]
        
        print("\n" + "="*70)
        print("PREGUNTAS Y RESPUESTAS")
        print("="*70 + "\n")
        
        for i, pregunta in enumerate(preguntas, 1):
            print(f"\n{'='*70}")
            print(f"PREGUNTA {i}: {pregunta}")
            print("="*70 + "\n")
            
            resultado = rag.hacer_pregunta(pregunta)
            respuesta_formateada = rag.formatear_respuesta_con_fuentes(resultado)
            print(respuesta_formateada)
            print("\n")
        
        # Modo interactivo
        print("\n" + "="*70)
        print("MODO INTERACTIVO")
        print("="*70)
        print("Ahora puedes hacer tus propias preguntas sobre los documentos")
        print("Escribe 'salir' para terminar\n")
        
        while True:
            try:
                pregunta_usuario = input("\nTu pregunta: ").strip()
                
                if not pregunta_usuario:
                    continue
                
                if pregunta_usuario.lower() in ['salir', 'exit', 'quit']:
                    print("\nGracias por usar el Sistema RAG. Hasta luego!")
                    break
                
                resultado = rag.hacer_pregunta(pregunta_usuario)
                respuesta_formateada = rag.formatear_respuesta_con_fuentes(resultado)
                print("\n" + respuesta_formateada)
                
            except KeyboardInterrupt:
                print("\n\nInterrumpido por el usuario. Hasta luego!")
                break
            except Exception as e:
                print(f"\nError: {e}")
        
    except Exception as e:
        print(f"\nError al inicializar el sistema RAG: {e}")
        print("\nAsegurate de:")
        print("1. Ollama este ejecutandose: 'ollama serve'")
        print("2. Tener el modelo gemma3n descargado: 'ollama pull gemma3n'")
        print("3. Tener documentos en la carpeta 'documentos/'")

