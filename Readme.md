<p align="center">
  <img src="https://img.shields.io/badge/RAG-Powered-blueviolet?style=for-the-badge&logo=openai&logoColor=white" alt="RAG Powered"/>
  <img src="https://img.shields.io/badge/Whisper-Large--v2-orange?style=for-the-badge&logo=openai&logoColor=white" alt="Whisper"/>
  <img src="https://img.shields.io/badge/Ollama-Local%20LLM-00C7B7?style=for-the-badge&logo=ollama&logoColor=white" alt="Ollama"/>
  <img src="https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python"/>
</p>

<h1 align="center">🎓 RAG-based AI Teaching Assistant</h1>

<p align="center">
  <strong>Turn any video course into an intelligent, searchable AI assistant — entirely offline.</strong>
</p>

<p align="center">
  <em>Ask natural-language questions about your course content and get precise answers<br/>with exact video numbers and timestamps. No cloud APIs. No subscriptions. 100% local.</em>
</p>

---

## ✨ What It Does

Imagine having a personal AI tutor that has **watched every single video** in your course and can instantly tell you:

> *"Semantic tags are taught in **Video #11 – Semantic Tags in HTML**, starting at **0:40**. The instructor begins by defining what semantic tags are, walks through visual examples at **0:55**, and wraps up with a summary around **4:03**."*

This project makes that possible by building a full **Retrieval-Augmented Generation (RAG)** pipeline that:

1. 🎬 **Extracts audio** from lecture videos
2. 🗣️ **Transcribes speech** into timestamped text chunks using OpenAI Whisper
3. 🧮 **Generates vector embeddings** for each chunk using BGE-M3 (via Ollama)
4. 🔍 **Performs semantic search** on user queries using cosine similarity
5. 🤖 **Generates human-friendly answers** with an LLM (Llama 3.2 via Ollama)

---

## 🏗️ Architecture

```
┌─────────────────────────────────────────────────────────────────────┐
│                        DATA INGESTION PIPELINE                      │
│                                                                     │
│   📹 Videos ──► 🎵 MP3 Audio ──► 📝 JSON Transcripts ──► 🧮 Vectors │
│    (FFmpeg)      (Whisper)         (BGE-M3 Embeddings)              │
│                                                                     │
│   01_process     02_mp3_to        03_preprocess                     │
│   _video_to_mp3  _json            _json                             │
└──────────────────────────────────┬──────────────────────────────────┘
                                   │
                                   ▼
                          ┌────────────────┐
                          │  embeddings    │
                          │   .joblib      │
                          │  (Vector DB)   │
                          └───────┬────────┘
                                  │
┌─────────────────────────────────┴───────────────────────────────────┐
│                         QUERY PIPELINE                              │
│                                                                     │
│   💬 User ──► 🧮 Query ──► 🔍 Cosine ──► 📋 Top-5 ──► 🤖 LLM     │
│   Question    Embedding   Similarity    Chunks     Response         │
│               (BGE-M3)                             (Llama 3.2)      │
│                                                                     │
│                    04_process_incoming                               │
└─────────────────────────────────────────────────────────────────────┘
```

---

## 🚀 Quick Start

### Prerequisites

| Tool | Purpose | Install |
|------|---------|---------|
| **Python 3.10+** | Runtime | [python.org](https://www.python.org/downloads/) |
| **FFmpeg** | Video → Audio conversion | [ffmpeg.org](https://ffmpeg.org/download.html) |
| **Ollama** | Local LLM & Embeddings | [ollama.com](https://ollama.com/download) |

### 1️⃣ Clone & Install

```bash
git clone https://github.com/YOUR_USERNAME/RAG-based_AI-TEACHING_ASSISTANT.git
cd RAG-based_AI-TEACHING_ASSISTANT
pip install -r requirements.txt
```

### 2️⃣ Pull the Required Ollama Models

```bash
# Embedding model (for semantic search)
ollama pull bge-m3

# Language model (for generating answers)
ollama pull llama3.2
```

### 3️⃣ Run the Pipeline

Follow the four numbered scripts in order:

```bash
# Step 1 — Extract audio from video files
python 01_process_video_to_mp3.py

# Step 2 — Transcribe audio to timestamped JSON
python 02_mp3_to_json.py

# Step 3 — Generate embeddings & build vector store
python 03_preprocess_json.py

# Step 4 — Ask questions!
python 04_process_incoming.py
```

---

## 📂 Project Structure

```
📦 RAG-based_AI-TEACHING_ASSISTANT
├── 01_process_video_to_mp3.py     # 🎬 Converts lecture videos → MP3 audio
├── 02_mp3_to_json.py              # 🗣️ Transcribes MP3 → timestamped JSON chunks
├── 03_preprocess_json.py          # 🧮 Generates BGE-M3 embeddings → joblib store
├── 04_process_incoming.py         # 🤖 Handles user queries via RAG pipeline
├── requirements.txt               # 📋 Python dependencies
├── prompt.txt                     # 💡 Example prompt template
├── response.txt                   # 📄 Sample AI response
├── embeddings.joblib              # 🗄️ Pre-computed vector store (generated)
├── rag_sample-videos/             # 📹 Input: Place your video files here
├── rag_all_audios/                # 🎵 Output: Extracted MP3 files
├── jsons/                         # 📝 Output: Timestamped transcript JSONs
└── Readme.md                      # 📖 You are here!
```

---

## 🔧 How Each Step Works

### Step 1 · `01_process_video_to_mp3.py`
Reads video files from `rag_sample-videos/`, extracts the audio track using **FFmpeg**, and saves MP3 files into `rag_all_audios/`. The file naming convention embeds the tutorial number for downstream use.

### Step 2 · `02_mp3_to_json.py`
Loads OpenAI's **Whisper `large-v2`** model and transcribes each MP3 file. Supports Hindi-to-English translation. Outputs structured JSON files containing:
```json
{
  "chunks": [
    {
      "number": "11",
      "title": "Semantic Tags in HTML",
      "start": 40.28,
      "end": 43.48,
      "text": "So, I would like to tell you what are Semantic Tags?"
    }
  ],
  "text": "Full transcript text..."
}
```

### Step 3 · `03_preprocess_json.py`
Sends each text chunk to **Ollama's BGE-M3** embedding model. Collects all chunks with their embeddings into a Pandas DataFrame and serializes it using **joblib** for fast loading.

### Step 4 · `04_process_incoming.py`
The interactive query engine:
1. Loads the pre-built vector store
2. Accepts a natural-language question from the user
3. Embeds the question using BGE-M3
4. Finds the **top 5 most similar** chunks via cosine similarity
5. Constructs a context-rich prompt with the matched chunks
6. Sends it to **Llama 3.2** via Ollama and prints the answer

---

## 💬 Example Usage

```
$ python 04_process_incoming.py

Ask a question: Where are semantic tags taught in the course?

🤖 Semantic tags are covered in Video #11 – "Semantic Tags in HTML".
   The instructor introduces the concept at around 0:40, provides
   visual examples starting at 0:55, and summarizes the topic
   near the 4:03 mark. Head over to Video 11 to dive in!
```

---

## 🛠️ Tech Stack

| Layer | Technology | Role |
|-------|-----------|------|
| **Audio Extraction** | FFmpeg | Strips audio from video files |
| **Speech-to-Text** | OpenAI Whisper (large-v2) | Transcribes & translates audio |
| **Embeddings** | BGE-M3 via Ollama | Creates dense vector representations |
| **Vector Search** | scikit-learn (cosine similarity) | Finds semantically similar chunks |
| **LLM Inference** | Llama 3.2 via Ollama | Generates natural-language answers |
| **Data Handling** | Pandas + NumPy + Joblib | DataFrame ops & serialization |

---

## 🎯 Use Cases

- 🏫 **Students** — Instantly find where a topic is taught in a long video course
- 👨‍🏫 **Educators** — Build a Q&A bot for your own course content
- 🏢 **Corporate Training** — Make internal training videos searchable
- 🎥 **Content Creators** — Let viewers navigate your content with natural language

---

## 🗺️ Roadmap

- [ ] 🌐 Web UI with Streamlit / Gradio
- [ ] 💾 Migrate to a dedicated vector database (ChromaDB / FAISS)
- [ ] 🔄 Incremental indexing for new videos
- [ ] 🌍 Multi-language support beyond Hindi ↔ English
- [ ] 📱 API endpoint for mobile / web integration
- [ ] 🎨 Clickable timestamp links in responses

---

## 🤝 Contributing

Contributions are welcome! Here's how to get started:

1. **Fork** the repository
2. **Create** a feature branch (`git checkout -b feature/amazing-feature`)
3. **Commit** your changes (`git commit -m 'Add amazing feature'`)
4. **Push** to the branch (`git push origin feature/amazing-feature`)
5. **Open** a Pull Request

---

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

---

<p align="center">
  <strong>Built with ❤️ and completely local AI</strong><br/>
  <sub>No data leaves your machine. Ever.</sub>
</p>
