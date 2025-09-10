# 🎤🤖 Demo RRHH Voice Agent

Un **demo rápido** de un agente virtual basado en **IA Generativa + RAG** con entrada y salida por voz.  
Pensado para escenarios de **contact centers y áreas de RRHH/e-commerce**, donde se necesita responder en tiempo real consultas sobre políticas internas, envíos, devoluciones y SLAs.

---

## 🚀 Características

- 🎙️ **Entrada por voz** usando el micrófono del usuario (ASR vía Google Speech Recognition).  
- ✍️ **Entrada manual** como alternativa.  
- 📚 **RAG (Retrieval-Augmented Generation)** con FAISS + SentenceTransformers.  
- 🤖 **LLM** vía [LiteLLM](https://github.com/BerriAI/litellm) (OpenAI, Anthropic, etc.).  
- ✅ **Compliance Checker** que aplica guardrails básicos.  
- 🔊 **Salida en voz** usando gTTS.  
- 🗄️ **Registro de interacciones en CRM (SQLite)**.  
- 📊 **Viewer en sidebar** con diagnóstico y últimos tickets.  
- ⚡ **Frontend en Streamlit**: simple, rápido y ejecutable localmente.

---

## 🗂️ Estructura del proyecto

```
demo_rrhh_voice/
├─ app.py              # App principal (Streamlit)
├─ rag.py              # Construcción del índice FAISS + búsqueda
├─ agents.py           # Orquestador + compliance checker
├─ crm.py              # Manejo de SQLite (tickets CRM)
├─ data/               # Documentos de políticas (RAG)
│   ├─ politicas_envios.txt
│   ├─ politicas_cambios.txt
│   └─ sla_logistica.txt
├─ requirements.txt    # Dependencias de Python
└─ README.md           # Este archivo
```

---

## ⚙️ Requisitos previos

- **Python 3.11+**  
- **Anaconda** (recomendado)  
- Cuenta en **OpenAI** (o proveedor compatible) y API key activa.  
- Micrófono funcional para entrada de voz.

---

## 🐍 Instalación con Anaconda

```bash
# Crear entorno
conda create -n demo_rrhh python=3.11 -y

# Activar entorno
conda activate demo_rrhh

# Instalar dependencias
pip install --upgrade pip
pip install -r requirements.txt

# En Windows, instalar PyAudio con Conda (mejor compatibilidad)
conda install -c anaconda pyaudio -y
```

---

## 🔑 Configuración de API Key

Configura tu clave de OpenAI en el entorno:

**Windows (PowerShell):**
```powershell
setx OPENAI_API_KEY "tu_api_key_aqui"
```

**Linux/macOS:**
```bash
export OPENAI_API_KEY="tu_api_key_aqui"
```

---

## ▶️ Ejecución

En la raíz del proyecto:

```bash
streamlit run app.py
```

Se abrirá automáticamente en [http://localhost:8501](http://localhost:8501).

---

## 🎮 Uso

1. Haz clic en **🎙️ Hablar** y formula tu consulta por voz.  
   Ejemplo:  
   > "Dónde está mi pedido MP-54821 y si puedo cambiar la remera por un talle M."

2. Alternativamente, escribe la consulta en la caja de texto.

3. Pulsa **⚡ Procesar** para obtener:
   - Respuesta en texto,
   - Respuesta en voz (audio),
   - Registro automático en CRM (SQLite).

4. Verifica en la **sidebar**:
   - Ruta de la base de datos,
   - Estado de la tabla `tickets`,
   - Últimos registros creados.

---

## 🗄️ Base de datos (CRM)

- Base: `crm.db` (creada automáticamente en la raíz del proyecto).  
- Tabla: `tickets`.  
- Esquema:
  ```sql
  CREATE TABLE tickets (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id TEXT,
    query TEXT,
    answer TEXT,
    context TEXT,
    compliance TEXT,
    created_at TEXT
  );
  ```

Para inspeccionar manualmente:
```bash
sqlite3 crm.db
sqlite> .tables
sqlite> SELECT * FROM tickets;
```

---

## 📊 Documentos de políticas (RAG)

Los archivos en `data/` alimentan el RAG. Ejemplos incluidos:
- `politicas_envios.txt`
- `politicas_cambios.txt`
- `sla_logistica.txt`

Puedes añadir más `.txt` con políticas oficiales y se indexarán automáticamente.

---

## 🧪 Ejemplo de interacción

**Escenario:** un usuario llama al contact center o usa la app de e-commerce y hace su consulta por voz.  

### 1. Pregunta del usuario (voz → texto)
> "Dónde está mi pedido MP-54821 y si puedo cambiar la remera por talle M."

Transcripción ASR:  
```
Dónde está mi pedido MP-54821 y si puedo cambiar la remera por talle M.
```

---

### 2. Recuperación de contexto (RAG)
Se consultan los archivos en `data/` y se encuentran fragmentos relevantes:

- `sla_logistica.txt`:  
  *"Las franjas horarias de entrega son: 9–13 h, 13–18 h, 18–22 h."*  
- `politicas_cambios.txt`:  
  *"Los cambios pueden realizarse dentro de los 30 días posteriores a la entrega."*  

---

### 3. Respuesta generada (LLM + compliance)
```
Tu pedido MP-54821 se encuentra en planta de distribución y será entregado mañana en la franja 18–22 h. 
Puedes cambiar la remera por talle M dentro de los 30 días posteriores a la entrega, siempre que el producto esté nuevo y con sus etiquetas. 
[Política Cambios §1; SLA Logística §2]
```

---

### 4. Respuesta al usuario (voz)
El sistema reproduce el audio con gTTS:  
🎧 *“Tu pedido MP-54821 se entregará mañana entre las 18 y 22 horas. Puedes cambiar la remera por talle M dentro de 30 días si está nueva y con etiquetas. ¿Deseas que reserve el talle M?”*

---

### 5. Registro en CRM (SQLite)
Nueva fila en la tabla `tickets`:

| id | user_id | query                                                         | answer (resumen)                                    | compliance | created_at          |
|----|---------|---------------------------------------------------------------|----------------------------------------------------|------------|---------------------|
| 1  | user123 | Dónde está mi pedido MP-54821 y si puedo cambiar la remera…   | Tu pedido… será entregado mañana… cambio en 30d…   | OK         | 2025-09-10 14:35:12 |

---

## 🧭 Diagramas

### Flujo end-to-end
```mermaid
flowchart LR
    subgraph UI[Streamlit UI]
      A[🎙️ Usuario habla / escribe] --> B{Entrada}
      B -->|Voz| C[ASR - SpeechRecognition]
      B -->|Texto| D[Texto directo]
      C --> E[Texto final]
      D --> E
    end

    subgraph Core[Core IA]
      E --> F[🔎 RAG: FAISS + SentenceTransformers]
      F --> G[🤖 LLM (LiteLLM/OpenAI)]
      G --> H[✅ Compliance Checker]
    end

    subgraph Outputs[Salidas]
      H --> I[🗣️ TTS (gTTS) -> Audio]
      H --> J[📝 Respuesta en pantalla]
      H --> K[🗄️ CRM (SQLite): tickets]
    end

    style UI fill:#f5f8ff,stroke:#84a9ff
    style Core fill:#f7fff5,stroke:#8ad38a
    style Outputs fill:#fff9f5,stroke:#ffb782
```

### Secuencia de un turno
```mermaid
sequenceDiagram
    participant U as Usuario
    participant UI as Streamlit
    participant ASR as ASR
    participant RAG as FAISS+Emb
    participant LLM as LLM (LiteLLM)
    participant CMP as Compliance
    participant TTS as gTTS
    participant DB as SQLite (CRM)

    U->>UI: Habla / Escribe
    UI->>ASR: Audio (si voz)
    ASR-->>UI: Texto transcrito
    UI->>RAG: query
    RAG-->>UI: context (k docs)
    UI->>LLM: query + context
    LLM-->>UI: respuesta preliminar
    UI->>CMP: respuesta
    CMP-->>UI: respuesta validada
    UI->>TTS: texto validado
    TTS-->>UI: audio mp3
    UI->>DB: INSERT ticket
    UI-->>U: Muestra texto + reproduce audio
```

### Arquitectura lógica
```mermaid
flowchart TB
  subgraph Client[Cliente Local]
    BROWSER[🧭 Navegador<br/>Streamlit UI]
    MIC[🎙️ Micrófono del sistema]
    SPK[🔊 Parlantes]
  end

  subgraph App[App Python (Local)]
    ST[🖥️ Streamlit App<br/>app.py]
    ASR[🗣️ ASR Wrapper<br/>speech_recognition]
    RAG[🔎 RAG Orchestrator]
    EMB[🧩 Embeddings<br/>SentenceTransformers]
    FAISS[(📚 Vector Index<br/>FAISS)]
    LLM[🤖 LLM Client<br/>LiteLLM -> OpenAI]
    CMP[✅ Compliance Checker]
    TTS[🗣️ TTS<br/>gTTS]
    CRM[(🗄️ SQLite<br/>crm.db)]
    DATA[(📄 data/*.txt)]
    ENV[(🔑 .env / ENV Vars)]
  end

  MIC -->|audio| ST
  ST --> ASR
  ASR -->|texto| ST

  ST -->|query| RAG
  RAG -->|embed| EMB
  EMB -->|vectores| FAISS
  RAG -->|contexto (k docs)| ST
  DATA --- RAG
  DATA --- EMB
  ENV --- LLM

  ST -->|prompt + contexto| LLM
  LLM -->|respuesta| ST
  ST --> CMP
  CMP -->|respuesta validada| ST

  ST --> TTS
  TTS -->|mp3| ST
  ST -->|INSERT| CRM

  ST -->|UI| BROWSER
  ST -->|audio| SPK

  style Client fill:#f5f8ff,stroke:#84a9ff
  style App fill:#f7fff5,stroke:#8ad38a
  style CRM fill:#fff4db,stroke:#ffb782
  style DATA fill:#fff4db,stroke:#ffb782
```

---

## 🌟 Roadmap / Mejoras futuras

- Sustituir Google Speech Recognition por **Whisper** (ASR local).  
- Sustituir gTTS por **pyttsx3** (TTS offline).  
- Viewer completo de tickets dentro de Streamlit (tabla filtrable).  
- Integración con un **CRM real** o APIs externas.  
- Guardrails avanzados (ej. [GuardrailsAI](https://github.com/shreyar/guardrails)).

---

## 👨‍💻 Autor

Proyecto desarrollado como **demo rápida** de un agente de voz con RAG y registro CRM, para escenarios de RRHH y e-commerce.
