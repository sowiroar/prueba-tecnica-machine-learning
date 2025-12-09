# Explicación de Soluciones

Completa este archivo con la explicación de tus soluciones para cada ejercicio.

## Ejercicio 1: Configuración Básica

**Decisión de diseño:**
- Modelo elegido: Gemma3n (Google) ejecutado localmente via Ollama
- Razon: No tengo acceso a la API de OpenAI por costos. Gemma3n es el mejor modelo de uso libre personal disponible, con 7.5GB de tamaño y excelente rendimiento para tareas de procesamiento de lenguaje natural
- Temperatura configurada en 0.3 para obtener resumenes mas consistentes y concisos
- Manejo de errores implementado en tres niveles:
  1. Validacion de entrada (texto None o vacio)
  2. Verificacion de conexion con Ollama al configurar el modelo
  3. Captura de excepciones durante la generacion del resumen

**Problemas encontrados:**
- El prompt inicial era demasiado simple y el modelo generaba respuestas con introducciones innecesarias como "El resumen es:" o "Este texto trata sobre:"
- La calidad de los resumenes variaba significativamente sin instrucciones claras sobre el formato esperado
- El modelo ocasionalmente excedia las 100 palabras solicitadas sin restricciones explicitas

**Solución implementada:**
- Refinamiento del prompt usando ingenieria de prompts con estructura clara:
  - ROL: Definir al modelo como "experto analista de contenido"
  - CONTEXTO: Explicar la naturaleza de la tarea
  - TAREA: Instrucciones especificas sobre que analizar y extraer
  - RESTRICCIONES: Limites claros (100 palabras, objetividad, preservar conceptos tecnicos)
  - FORMATO DE RESPUESTA: Especificacion explicita de no incluir introducciones ni comentarios adicionales
- Esta estructura mejoro significativamente la consistencia y calidad de los resumenes generados
- Implementacion de contador de palabras para validar el output
- Sistema robusto de manejo de errores con mensajes descriptivos para facilitar debugging 

---

## Ejercicio 2: Cadenas (Chains)

**Decisión de diseño:**
- Tipo de chain: SequentialChain con dos LLMChain encadenadas
- Primera cadena: Genera exactamente 3 preguntas numeradas sobre el tema usando ingenieria de prompts
- Segunda cadena: Toma las preguntas generadas y produce respuestas en formato JSON estructurado
- StructuredOutputParser: Utilizado con ResponseSchema para definir el formato esperado (pregunta, respuesta)
- Modelo: Gemma3n via Ollama con temperatura 0.5 para balance entre creatividad y consistencia
- Separacion de responsabilidades: Cada cadena tiene una tarea especifica y bien definida

**Problemas encontrados:**
- Configurar el OutputParser para que el modelo genere JSON valido fue complejo inicialmente
- El modelo gemma3n a veces incluye texto adicional antes o despues del JSON, no solo el JSON puro
- Los modelos locales no siempre respetan el formato JSON estrictamente como lo haria GPT-4
- Hubo que implementar parsing robusto con regex para extraer bloques JSON del texto de respuesta
- La documentacion de LangChain mostro warnings de deprecacion para LLMChain, pero SequentialChain aun lo requiere
- Balancear la temperatura para obtener respuestas creativas pero que respeten el formato JSON

**Solución implementada:**
- Uso de StructuredOutputParser.from_response_schemas() para definir el schema de salida
- Las instrucciones de formato del parser se inyectan automaticamente en el prompt usando partial_variables
- Implementacion de parsing robusto con tres niveles de fallback:
  1. Intentar parsear con StructuredOutputParser
  2. Si falla, buscar bloques JSON con regex y parsear con json.loads()
  3. Si falla todo, crear estructura basica manualmente
- Uso de regex para extraer preguntas numeradas del texto (patron r'^\d+\.')
- SequentialChain conecta ambas cadenas pasando output_key de una como input de la siguiente
- Sistema de validacion que asegura siempre retornar exactamente 3 preguntas con respuestas
- Doble formato de salida: texto legible para humanos y JSON estructurado para procesamiento 

---

## Ejercicio 3: Prompts y Templates

**Decisión de diseño:**
- Tres templates especializados usando PromptTemplate para cada estilo: FORMAL, INFORMAL y TECNICO
- Cada template estructurado con ingenieria de prompts: ROL, CONTEXTO, TAREA, RESTRICCIONES y FORMATO
- Variables incluidas en todos los templates: `pregunta` (lo que el usuario pregunta) y `contexto` (situacion del usuario)
- Sistema modular con funcion `crear_template_estilo()` que retorna el template apropiado segun el enum EstiloRespuesta
- Implementacion adicional de templates personalizados dinamicos mediante `crear_template_personalizado()` que acepta instrucciones arbitrarias y lista de variables
- Modelo: Gemma3n con temperatura 0.7 para mantener creatividad sin perder coherencia
- Validacion exhaustiva de parametros en todas las funciones (pregunta, contexto, estilo, variables)

**Problemas encontrados:**
- Lograr que el modelo respete consistentemente el estilo solicitado requirio prompts muy descriptivos
- Los modelos locales como gemma3n tienden a mezclar estilos si las instrucciones no son suficientemente claras
- El estilo TECNICO a veces se volvia demasiado verboso sin restricciones explicitas de concision
- El estilo INFORMAL podia volverse demasiado casual y perder profesionalismo sin guidelines apropiadas
- Templates personalizados necesitaban construccion dinamica de placeholders para variables arbitrarias
- Balancear la flexibilidad de templates personalizados con la seguridad de validacion de inputs

**Solución implementada:**
- Cada template incluye un ROL especifico que le da identidad al modelo (profesor formal, amigo cercano, ingeniero senior)
- RESTRICCIONES muy especificas para cada estilo:
  - FORMAL: lenguaje profesional, estructura introduccion-desarrollo-conclusion, evitar coloquialismos
  - INFORMAL: lenguaje casual, analogias cotidianas, expresiones coloquiales apropiadas
  - TECNICO: terminologia precisa, detalles de implementacion, mencionar trade-offs
- Sistema de validacion completo que verifica tipos, valores vacios y formato correcto antes de ejecutar
- Funcion `crear_template_personalizado()` construye templates dinamicos con formato consistente
- Uso de f-strings para construir placeholders dinamicos: `{var.upper()}: {{{var}}}`
- Funcion auxiliar `ejecutar_template_personalizado()` para ejecutar templates custom con diccionario de valores
- Manejo de excepciones especificas: ValueError para validacion, KeyError para variables faltantes
- Ejemplos demostrativos que muestran la misma pregunta con los 3 estilos y un caso de template personalizado complejo 

---

## Ejercicio 4: Agentes y Herramientas

**Decisión de diseño:**
- Agente: ZERO_SHOT_REACT_DESCRIPTION usando initialize_agent de LangChain
- Herramientas implementadas:
  1. Calculadora: Evaluacion segura de expresiones matematicas con namespace restringido
  2. Busqueda Web: Tavily Search API (despues de intentar DuckDuckGo sin exito)
- Modelo: Gemma3n via Ollama con temperatura 0.1 para mayor precision en las decisiones
- Configuracion del agente: max_iterations=5, handle_parsing_errors=True, verbose=True
- Sistema de fallback: Si una herramienta no esta disponible, el agente continua con las restantes
- Validacion exhaustiva de entradas en todas las funciones
- Wrapper personalizado para cada herramienta con manejo de errores especifico

**Problemas encontrados:**
- DuckDuckGoSearchRun de langchain_community no se pudo importar correctamente a pesar de tener la libreria instalada
- La documentacion oficial de LangChain sugiere usar DuckDuckGo pero tiene problemas de compatibilidad en algunas instalaciones
- Los modelos locales como gemma3n son mas lentos en el razonamiento de agentes comparado con GPT-4
- El agente ZERO_SHOT_REACT a veces intenta usar herramientas multiples veces innecesariamente
- Warnings de deprecacion constantes: LLMChain y initialize_agent estan deprecados en favor de LangGraph
- La calculadora necesitaba proteccion contra codigo malicioso usando eval() de forma segura
- Limitar el output de busqueda web para no saturar el contexto del modelo

**Solución implementada:**
- Cambio de DuckDuckGo a Tavily Search API que es mas confiable y tiene mejor integracion con LangChain
- Calculadora implementada con eval() en namespace restringido:
  - Solo permite operaciones matematicas seguras (math module, operadores basicos)
  - Soporte para funciones: sqrt, pow, sin, cos, tan, log, pi, e
  - Manejo especifico de errores: ZeroDivisionError, ValueError, SyntaxError
  - Redondeo a 6 decimales para evitar imprecisiones de punto flotante
- Tavily Search wrapper que:
  - Limita resultados a 3 para reducir costo y contexto
  - Formatea output con contenido y fuente (URL) de manera estructurada
  - Trunca cada resultado a 200 caracteres
  - Maneja errores de API key faltante con mensajes claros
- Sistema de importacion con try-except que captura ImportError y permite continuar sin la herramienta
- Descripcion detallada de cada herramienta para que el agente sepa cuando usarlas
- Verbose=True permite observar el razonamiento del agente (Thought, Action, Observation)
- Configuracion de TAVILY_API_KEY via variables de entorno con python-dotenv 

---

## Ejercicio 5: Memoria y Conversación

**Decisión de diseño:**
- Memoria: ConversationBufferWindowMemory con k=5 (mantiene solo los últimos 5 intercambios)
- Ventaja de ventana fija: Previene que el contexto crezca indefinidamente y sature el modelo
- Modelo: Gemma3n via Ollama con temperatura 0.7 para respuestas naturales y conversacionales
- Prompt personalizado estructurado con ROL de "asistente conversacional amigable y útil"
- Variables en prompt: `history` (historial de mensajes) e `input` (mensaje actual del usuario)
- ConversationChain de LangChain para manejar el flujo conversacional automáticamente
- Métodos implementados:
  1. `enviar_mensaje()`: Procesa mensajes y mantiene contexto
  2. `obtener_historial()`: Extrae y formatea pares usuario-asistente
  3. `limpiar_memoria()`: Resetea la conversación
  4. `obtener_resumen()`: Genera estadísticas y temas abordados
- Interfaz dual: Modo demo automático + modo interactivo con comandos especiales

**Problemas encontrados:**
- ConversationBufferWindowMemory almacena mensajes como objetos Message, no como strings simples
- Necesidad de extraer el contenido usando `.content` para formatear el historial legible
- Los mensajes se almacenan secuencialmente (usuario, asistente, usuario, asistente), requiere procesamiento por pares
- El resumen de contexto necesitaba análisis básico de patrones en el texto (nombres, estudios)
- Validación de entrada vacía era crítica para evitar errores en la cadena de conversación
- Manejar KeyboardInterrupt (Ctrl+C) para permitir salida limpia del modo interactivo

**Solución implementada:**
- Uso de `memory.load_memory_variables({})` para acceder al historial almacenado como lista de mensajes
- Función `obtener_resumen()` con análisis básico de patrones usando búsqueda de keywords
- Sistema de validación completo con `ValueError` para mensajes vacíos
- Modo interactivo con detección de comandos especiales antes de enviar al chatbot:
  - `historial`: Muestra conversación completa
  - `resumen`: Estadísticas y temas
  - `limpiar`: Resetea memoria
  - `salir`: Termina programa
- Manejo de excepciones para KeyboardInterrupt y errores generales con mensajes descriptivos
- Formato visual mejorado con separadores (`=` y `-`) para mejor legibilidad
- Return_messages=True en ConversationBufferWindowMemory para obtener objetos Message completos
- Memory_key="history" para consistencia con la variable del prompt template

---

## Ejercicio 6: RAG

**Decisión de diseño:**
- Embeddings: OllamaEmbeddings con modelo "embedding-gema" (modelo especializado para embeddings, 274MB)
- Vector Store: FAISS (Facebook AI Similarity Search) - rápido, eficiente, funciona en memoria sin servidor externo
- LLM: Gemma3n via Ollama con temperatura 0.3 para respuestas precisas basadas en documentos
- Carga de documentos: DirectoryLoader con TextLoader para archivos .txt de la carpeta documentos/
- Text Splitting: RecursiveCharacterTextSplitter con chunk_size=500, overlap=50
  - Separadores jerárquicos: párrafos, líneas, oraciones, espacios
  - Chunks pequeños para embeddings más precisos y contexto manejable
- Retrieval: Top 3 chunks más relevantes usando similarity search
- Chain: RetrievalQA con chain_type="stuff" (concatena todos los documentos recuperados)
- Prompt personalizado: Instruye explícitamente al modelo a citar fuentes y responder solo con información del contexto
- Metadata enriquecida: nombre_archivo y chunk_id para citación precisa
- Arquitectura modular: Métodos separados para cada fase (cargar, dividir, vectorizar, consultar, formatear)

**Problemas encontrados:**
- Necesidad de modelo especializado: Los LLMs de texto no generan embeddings, se requiere modelo específico
- Instalación de modelo embedding: Requerido descargar modelo específico con `ollama pull embedding-gema`
- Balance chunk_size: Chunks muy grandes diluyen la precisión semántica, muy pequeños pierden contexto
- Citación de fuentes: Modelos locales no citan fuentes naturalmente como GPT-4, requiere prompt engineering explícito
- Formato de respuesta: Sin instrucciones claras, el modelo a veces ignora el contexto y responde con conocimiento general
- Encoding de archivos: Necesario especificar UTF-8 explícitamente para evitar errores con caracteres especiales en español

**Solución implementada:**
- Uso de modelo especializado "embedding-gema" descargado con `ollama pull embedding-gema`
- OllamaEmbeddings configurado con modelo específico para embeddings, no para texto
- FAISS.from_documents() crea índice vectorial optimizado para búsquedas de similitud coseno
- RecursiveCharacterTextSplitter con configuración balanceada:
  - chunk_size=500: Suficiente contexto sin saturar
  - chunk_overlap=50: Evita perder información en límites de chunks
  - Separadores jerárquicos mantienen coherencia semántica
- Metadata enriquecida en cada chunk:
  - nombre_archivo: Extraído del path completo para citación clara
  - chunk_id: Identificador único numérico para referencia
- Prompt template estructurado con ingeniería de prompts:
  - ROL: "asistente experto que responde basándose ÚNICAMENTE en el contexto"
  - INSTRUCCIONES: Usar solo contexto, citar fuentes, ser preciso, decir cuando no sabe
  - Variables: context (chunks recuperados), question (pregunta usuario)
  - Formato: Respuesta + citas explícitas a documentos
- RetrievalQA con return_source_documents=True para acceder a los chunks originales
- Método formatear_respuesta_con_fuentes() que estructura la salida:
  - Respuesta del modelo
  - Lista numerada de fuentes con: nombre documento, chunk_id, extracto (200 chars)
- Sistema de búsqueda con k=3 (top 3 chunks más relevantes balancean precisión y contexto)
- Manejo robusto de errores en cada fase: carga, vectorización, consulta
- DirectoryLoader con encoding='utf-8' para compatibilidad con documentos en español
- Validación de rutas y existencia de documentos antes de procesar
- Doble modo de uso: Demo automático con 5 preguntas predefinidas + modo interactivo
- Try-except comprehensivo que captura errores y proporciona mensajes de diagnóstico claros

---

## Instrucciones para Ejecutar

### Ejercicio 1
Asegurate de que Ollama este ejecutandose antes de correr el script.
```bash
python soluciones/ejercicio_1_basico.py
```

### Ejercicio 2
Asegurate de que Ollama este ejecutandose antes de correr el script.
```bash
python soluciones/ejercicio_2.py
```

### Ejercicio 3
Asegurate de que Ollama este ejecutandose antes de correr el script.
```bash
python soluciones/ejercicio_3.py
```

### Ejercicio 4
Asegurate de que Ollama este ejecutandose y tener configurada TAVILY_API_KEY en tu .env
```bash
# Instalar dependencias
pip install tavily-python

# Configurar API key en .env
echo "TAVILY_API_KEY=tu_api_key" >> .env

# Ejecutar
python soluciones/ejercicio_4.py
```
Obtener API key gratuita en: https://tavily.com/

### Ejercicio 5
Asegurate de que Ollama este ejecutandose antes de correr el script.
```bash
python soluciones/ejercicio_5.py
```
El chatbot incluye:
- Modo demo con conversación predefinida
- Modo interactivo con comandos: `historial`, `resumen`, `limpiar`, `salir`
- Memoria de últimos 5 mensajes

### Ejercicio 6
Asegurate de tener Ollama ejecutándose y el modelo de embeddings instalado:
```bash
# Instalar modelo de embeddings (primera vez)
ollama pull embedding-gema

# Ejecutar el sistema RAG
python soluciones/ejercicio_6.py
```
El sistema incluye:
- Carga automática de 3 documentos sobre LangChain
- Vector store FAISS con embeddings de Ollama
- Modo demo con 5 preguntas predefinidas
- Modo interactivo para preguntas personalizadas
- Citación de fuentes con nombre de documento y extractos

## Notas Adicionales

- Agrega aquí cualquier observación, mejora sugerida, o dificultad encontrada
- 

