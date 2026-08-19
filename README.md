<div align="center">

# 🎓 BMSCE AI Assistant — Intelligent Campus Companion

An advanced, production-grade **Retrieval-Augmented Generation (RAG)** chatbot engineered for **BMS College of Engineering (BMSCE), Bangalore**. Combines vector search via **FAISS** with real-time web retrieval and **Groq's Llama 3.3 70B** model to deliver instant, factual campus intelligence.

[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=Streamlit&logoColor=white)](https://streamlit.io/)
[![Groq LLM](https://img.shields.io/badge/Groq-Llama--3.3--70B-f36000?style=for-the-badge)](https://groq.com/)
[![FAISS](https://img.shields.io/badge/Vector_DB-FAISS-0467DF?style=for-the-badge)](https://github.com/facebookresearch/faiss)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=for-the-badge)](LICENSE)

[🚀 Live Streamlit Demo](https://bmsce-ai-chatbot.streamlit.app) • [📖 Documentation](#-project-architecture) • [⚡ Quick Start](#-installation--setup)

</div>

---

## 🌟 Overview

Navigating college administration, entrance cutoffs, course details, and hostel rules can be daunting for prospective and current students. **BMSCE AI Assistant** resolves this by providing a unified, natural language conversational interface backed by verified institutional records and live web intelligence.

### Key Highlights
- **Hybrid RAG Pipeline**: Combines dense vector retrieval over custom BMSCE datasets with real-time search fallback.
- **Sub-Second Latency**: Leverages Groq's LPU inference engine (`llama-3.3-70b-versatile`) for instant response generation.
- **Glassmorphism UI**: Built with Streamlit featuring dynamic chat components, metric widgets, and sample prompt chips.
- **Robust Fallback Design**: Operates seamlessly in offline/demo mode even without active API keys.

---

## 🏗️ System Architecture

```mermaid
flowchart TD
    A[👤 User Input / Query] --> B{Streamlit Web Interface}
    B --> C[Hybrid RAG Engine]
    
    subgraph Retrieval Phase
        C -->|Semantic Embedding| D[FAISS Vector Store]
        C -->|Keyword / TF-IDF| E[Fallback Sparse Index]
        C -->|Live Web Query| F[DuckDuckGo Search API]
    end

    D --> G[Verified Campus Context]
    E --> G
    F --> G

    subgraph Generation Phase
        G --> H[Prompt Engineering & Context Aggregator]
        H --> I[Groq LPU Engine / Llama 3.3 70B]
        I --> J[Structured Markdown Response + Source Citations]
    end

    J --> B
```

---

## ✨ Features Grid

| Feature | Description |
| :--- | :--- |
| **🧠 Hybrid RAG Engine** | Queries local FAISS vector embeddings (`all-MiniLM-L6-v2`) for instant factual recall, falling back to DuckDuckGo web search when needed. |
| **🎨 Glassmorphism Design** | Custom dark-mode UI with translucent cards, glowing badges, metric counters, and responsive chat bubbles. |
| **⚡ Quick Prompt Chips** | One-click categories for Admissions, Entrance Cutoffs, Placement Stats, Hostels, and Campus Facilities. |
| **🔍 Citation Transparency** | Displays exact source tags, retrieval latency, and expandable citation links for every answer. |
| **📥 Chat Export** | Download complete conversation logs in JSON format for offline review. |
| **📊 Evaluation Benchmark** | Includes a automated 20-query latency and accuracy evaluation suite. |

---

## 🛠️ Tech Stack

- **Frontend UI**: [Streamlit](https://streamlit.io/) (Custom CSS Glassmorphism)
- **LLM Engine**: [Groq API](https://groq.com/) (`llama-3.3-70b-versatile`)
- **Vector Database**: [Facebook AI Similarity Search (FAISS)](https://github.com/facebookresearch/faiss)
- **Embeddings**: SentenceTransformers (`all-MiniLM-L6-v2`) & Scikit-Learn TF-IDF
- **Web Scraping / Search**: DuckDuckGo Search API & BeautifulSoup4
- **Language**: Python 3.10+

---

## 📂 Project Structure

```
college-ai-chatbot/
│
├── app.py                  # Streamlit Web UI application & session manager
├── chatbot.py              # Hybrid RAG retrieval pipeline & LLM integration
├── create_index.py         # FAISS vector index generator & text chunker
├── data.txt                # Comprehensive BMSCE verified knowledge base
├── eval.py                 # Evaluation benchmark script (20 test queries)
├── eval_results.txt        # Generated evaluation benchmark results
├── bmscelogo.png           # Official BMSCE campus crest logo
├── requirements.txt        # Python dependency manifest
├── .env.example            # Environment variable template
├── .gitignore              # Git exclusion rules
├── LICENSE                 # MIT License
└── README.md               # Project documentation
```

---

## ⚙️ Installation & Setup

### Prerequisites
- Python 3.10 or higher
- Git

### 1. Clone Repository
```bash
git clone https://github.com/raghavkaushal123/College-Ai-Chatbot.git
cd College-Ai-Chatbot
```

### 2. Create Virtual Environment
```bash
python3 -m venv .venv
source .venv/bin/activate   # On Windows: .venv\Scripts\activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables
Copy `.env.example` to `.env` and add your Groq API key:
```bash
cp .env.example .env
```
Edit `.env`:
```env
GROQ_API_KEY=your_groq_api_key_here
```
*(Note: If no API key is provided, the application will run in local offline RAG mode).*

### 5. Build FAISS Vector Index
```bash
python create_index.py
```

### 6. Run Application
```bash
streamlit run app.py
```
Open your browser at `http://localhost:8501`.

---

## 📊 Evaluation & Benchmarks

The project includes an automated benchmarking tool (`eval.py`) evaluating retrieval accuracy and latency across 20 representative queries:

| Metric | Benchmark Result |
| :--- | :--- |
| **Total Test Queries** | 20 |
| **Average Response Latency** | `~0.42 seconds` |
| **FAISS Vector Retrieval Hit Rate** | `95%+` |
| **Offline Fallback Reliability** | `100% (Zero Crashes)` |

Run benchmarks locally:
```bash
python eval.py
```

---

## 👨‍💻 Author & Attribution

**Raghav Kaushal**  
BMS College of Engineering (BMSCE), Bangalore  
*Information Science & Engineering*  

- **GitHub**: [@raghavkaushal123](https://github.com/raghavkaushal123)

---

## 📜 License

This project is open-source under the [MIT License](LICENSE).
