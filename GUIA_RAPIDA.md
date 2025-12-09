# Guía Rápida de LangChain

Esta guía contiene información útil para completar la prueba técnica.

## Conceptos Clave

### 1. Modelos de Lenguaje (LLMs)

```python
from langchain_openai import ChatOpenAI

# OpenAI
llm = ChatOpenAI(model_name="gpt-3.5-turbo", temperature=0.7)

# HuggingFace (local)
from langchain_community.llms import HuggingFacePipeline
```

### 2. Prompts y Templates

```python
from langchain.prompts import PromptTemplate

template = PromptTemplate(
    input_variables=["tema", "estilo"],
    template="Explica {tema} en un estilo {estilo}."
)
```

### 3. Cadenas (Chains)

```python
from langchain.chains import LLMChain

chain = LLMChain(llm=llm, prompt=template)
resultado = chain.run(tema="IA", estilo="técnico")
```

### 4. Memoria

```python
from langchain.memory import ConversationBufferMemory

memory = ConversationBufferMemory()
memory.save_context({"input": "Hola"}, {"output": "¡Hola! ¿Cómo estás?"})
```

### 5. Agentes

```python
from langchain.agents import initialize_agent, AgentType

agente = initialize_agent(
    tools=[herramienta1, herramienta2],
    llm=llm,
    agent=AgentType.ZERO_SHOT_REACT_DESCRIPTION,
    verbose=True
)
```

### 6. RAG (Retrieval Augmented Generation)

```python
from langchain.document_loaders import TextLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.embeddings import OpenAIEmbeddings
from langchain.vectorstores import Chroma

# Cargar documentos
loader = TextLoader("documento.txt")
documents = loader.load()

# Dividir en chunks
text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000)
chunks = text_splitter.split_documents(documents)

# Crear embeddings y vector store
embeddings = OpenAIEmbeddings()
vectorstore = Chroma.from_documents(chunks, embeddings)

# Buscar documentos relevantes
docs = vectorstore.similarity_search("pregunta")
```

## Recursos Útiles

- **Documentación oficial**: https://python.langchain.com/
- **Ejemplos**: https://github.com/langchain-ai/langchain/tree/master/templates
- **API Reference**: https://api.python.langchain.com/

## Tips para la Prueba

1. **Empieza simple**: Comienza con implementaciones básicas y luego agrega complejidad
2. **Maneja errores**: Siempre incluye try-except para APIs externas
3. **Prueba frecuentemente**: Ejecuta tu código después de cada función implementada
4. **Documenta**: Comenta tu código, especialmente las decisiones de diseño
5. **Usa modelos gratuitos**: Si no tienes API keys, usa HuggingFace o modelos locales

## Modelos Alternativos (Sin API Key)

### HuggingFace (Gratuito)

```python
from langchain_community.llms import HuggingFacePipeline
from transformers import pipeline

pipe = pipeline("text-generation", model="gpt2")
llm = HuggingFacePipeline(pipeline=pipe)
```

### Ollama (Local)

```python
from langchain_community.llms import Ollama

llm = Ollama(model="llama2")
```

## Estructura de un Proyecto LangChain Típico

```
proyecto/
├── config.py          # Configuración y variables de entorno
├── models.py          # Configuración de modelos
├── chains.py          # Definición de cadenas
├── agents.py          # Configuración de agentes
├── tools.py           # Herramientas personalizadas
└── main.py            # Punto de entrada
```

## Errores Comunes

1. **Olvidar cargar variables de entorno**: Usa `python-dotenv` y `load_dotenv()`
2. **No validar entradas**: Siempre valida que los parámetros no sean None o vacíos
3. **Rate limits**: Implementa retry logic para APIs externas
4. **Memoria no persistente**: La memoria se pierde al reiniciar, considera persistencia

## Ejemplo Completo Mínimo

```python
from langchain_openai import ChatOpenAI
from langchain.prompts import PromptTemplate
from langchain.chains import LLMChain
from dotenv import load_dotenv

load_dotenv()

# Configurar modelo
llm = ChatOpenAI(temperature=0.7)

# Crear prompt
prompt = PromptTemplate(
    input_variables=["pregunta"],
    template="Responde esta pregunta: {pregunta}"
)

# Crear chain
chain = LLMChain(llm=llm, prompt=prompt)

# Ejecutar
respuesta = chain.run(pregunta="¿Qué es Python?")
print(respuesta)
```

¡Buena suerte con la prueba! 🚀

