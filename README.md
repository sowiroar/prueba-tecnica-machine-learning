# Prueba Técnica - Practicante de Ingeniería de Sistemas
## Enfoque: Inteligencia Artificial y LangChain

## 📋 Descripción General

Esta prueba técnica está diseñada para evaluar tus conocimientos y habilidades en:
- Programación en Python
- Fundamentos de Inteligencia Artificial y Machine Learning
- Uso de LangChain para construir aplicaciones con LLMs
- Resolución de problemas prácticos
- Buenas prácticas de desarrollo

## ⏱️ Tiempo Estimado

**Tiempo máximo: 4 horas**

## 🎯 Objetivos de la Prueba

1. Demostrar comprensión de los conceptos básicos de LangChain
2. Implementar soluciones prácticas usando LLMs
3. Crear aplicaciones funcionales con integración de IA
4. Aplicar buenas prácticas de código y documentación

## 📦 Requisitos Previos

- Python 3.8 o superior
- Conocimientos básicos de Python
- Conocimientos básicos de APIs REST
- Acceso a internet (para descargar dependencias y usar APIs)

## 🚀 Configuración Inicial

1. Clona o descarga este repositorio
2. Crea un entorno virtual:
   ```bash
   python -m venv venv
   source venv/bin/activate  # En Windows: venv\Scripts\activate
   ```
3. Instala las dependencias:
   ```bash
   pip install -r requirements.txt
   ```
4. Configura tus variables de entorno (ver sección de configuración)

## 📁 Estructura del Proyecto

```
prueba-tecnica-ia/
├── README.md                 # Este archivo
├── requirements.txt          # Dependencias del proyecto
├── .env.example             # Ejemplo de variables de entorno
├── ejercicios/
│   ├── ejercicio_1_basico.py
│   ├── ejercicio_2_chains.py
│   ├── ejercicio_3_prompts.py
│   ├── ejercicio_4_agents.py
│   ├── ejercicio_5_memoria.py
│   └── ejercicio_6_rag.py
├── soluciones/
│   └── (aquí irán tus soluciones)
└── tests/
    └── (tests opcionales)
```

## 📝 Ejercicios

### Ejercicio 1: Configuración Básica (20 puntos)
**Tiempo estimado: 30 minutos**

Crea un script que:
- Configure LangChain con un modelo de lenguaje (OpenAI, HuggingFace, o local)
- Implemente una función simple que reciba un texto y devuelva un resumen
- Maneje errores básicos (API no disponible, texto vacío, etc.)

**Archivo:** `soluciones/ejercicio_1.py`

### Ejercicio 2: Cadenas (Chains) Simples (25 puntos)
**Tiempo estimado: 45 minutos**

Implementa una cadena que:
- Tome un tema como entrada
- Genere 3 preguntas sobre ese tema
- Responda cada pregunta
- Formatee la salida de manera legible

**Archivo:** `soluciones/ejercicio_2.py`

### Ejercicio 3: Prompts y Templates (20 puntos)
**Tiempo estimado: 40 minutos**

Crea un sistema de prompts que:
- Use PromptTemplate de LangChain
- Permita personalizar el estilo de respuesta (formal, informal, técnico)
- Genere respuestas adaptadas según el contexto proporcionado

**Archivo:** `soluciones/ejercicio_3.py`

### Ejercicio 4: Agentes y Herramientas (25 puntos)
**Tiempo estimado: 60 minutos**

Desarrolla un agente que:
- Pueda realizar búsquedas web (usando una herramienta de búsqueda)
- Calcule operaciones matemáticas
- Responda preguntas combinando ambas capacidades
- Maneje casos donde la herramienta no esté disponible

**Archivo:** `soluciones/ejercicio_4.py`

### Ejercicio 5: Memoria y Conversación (20 puntos)
**Tiempo estimado: 40 minutos**

Implementa un chatbot con memoria que:
- Recuerde el contexto de la conversación
- Mantenga un historial de los últimos 5 mensajes
- Permita hacer preguntas de seguimiento basadas en el contexto

**Archivo:** `soluciones/ejercicio_5.py`

### Ejercicio 6: RAG (Retrieval Augmented Generation) (30 puntos)
**Tiempo estimado: 60 minutos**

Crea un sistema RAG que:
- Cargue y procese documentos de texto (al menos 3 documentos de ejemplo)
- Cree un vector store usando embeddings
- Permita hacer preguntas sobre el contenido de los documentos
- Cite las fuentes de donde obtuvo la información

**Archivo:** `soluciones/ejercicio_6.py`

## 🔧 Configuración

1. Copia el archivo `.env.example` a `.env`
2. Configura tus API keys (si usas servicios externos):
   ```env
   OPENAI_API_KEY=tu_api_key_aqui
   # O usa modelos locales/huggingface
   ```

## ✅ Criterios de Evaluación

1. **Funcionalidad (40%)**: El código funciona correctamente y cumple los requisitos
2. **Calidad de Código (25%)**: Código limpio, bien estructurado, con comentarios apropiados
3. **Manejo de Errores (15%)**: Implementación adecuada de manejo de excepciones
4. **Creatividad (10%)**: Soluciones innovadoras o mejoras adicionales
5. **Documentación (10%)**: Comentarios claros y documentación de funciones

## 📤 Entrega

1. Completa todos los ejercicios en la carpeta `soluciones/`
2. Asegúrate de que cada archivo sea ejecutable independientemente
3. Incluye un archivo `SOLUCIONES.md` con:
   - Explicación breve de cada solución
   - Decisiones de diseño importantes
   - Problemas encontrados y cómo los resolviste
   - Instrucciones para ejecutar cada ejercicio

## 💡 Tips

- Lee la documentación de LangChain: https://python.langchain.com/
- Prueba tu código frecuentemente
- No te preocupes si no completas todos los ejercicios, es mejor tener menos ejercicios bien hechos
- Usa modelos gratuitos o locales si no tienes acceso a APIs pagas
- Documenta tu proceso de pensamiento

## 🆘 Recursos Útiles

- [Documentación de LangChain](https://python.langchain.com/)
- [Guía de Python](https://docs.python.org/3/)
- [OpenAI API Docs](https://platform.openai.com/docs) (si usas OpenAI)

## 📧 Preguntas

Si tienes dudas durante la prueba, documenta tus suposiciones y continúa. La capacidad de tomar decisiones con información incompleta también es evaluada.

¡Buena suerte! 🚀

