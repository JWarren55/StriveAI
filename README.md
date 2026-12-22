# StriveAI — Personal Learning and Comprehension Agent

**AI designed to strengthen human understanding, not replace it.**

StriveAI is an AI-powered personal learning assistant designed to build a personalized knowledge base, evaluate comprehension, track learning progress, and improve long-term knowledge retention.

Unlike traditional AI assistants that primarily focus on generating answers, StriveAI aims to encourage active learning by identifying knowledge gaps, assessing understanding, and adapting to a user's individual learning needs.

## Project Objectives

- Encourage independent thinking and active learning.
- Build a personalized, searchable knowledge base.
- Generate explanations grounded in relevant source material.
- Assess comprehension rather than simply provide answers.
- Track mastery across topics and individual knowledge units.
- Improve long-term retention through adaptive review and spaced repetition.

## Current Functionality

- Local text embedding generation using Sentence Transformers.
- Manual cosine similarity implementation using NumPy.
- Semantic search and Top-K information retrieval.
- In-memory knowledge base with unique information identifiers.
- Source attribution and metadata storage.
- Precomputed embeddings for efficient retrieval.
- Reusable input validation and exception handling.
- Modular embedding model architecture.
- Experimental retrieval-augmented generation (RAG) using Ollama and Qwen3.

## System Architecture

StriveAI follows a modular architecture that separates information storage, semantic retrieval, language model generation, and learning management.

```mermaid
flowchart TD
    A[User] --> B[AI Tutor - Planned]
    B --> C[Knowledge Base]
    B --> D[LLM Provider - Planned]
    C --> E[Embedding Model]
    C --> F[Vector Utilities]
    C --> G[Input Validators]
    D --> H[Ollama]
    I[Information Sources - Planned] --> C
    J[Learning Engine - Planned] --> C
```

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core application development |
| NumPy | Vector mathematics and similarity calculations |
| Sentence Transformers | Semantic text embeddings |
| all-MiniLM-L6-v2 | Local embedding model |
| Ollama | Local LLM inference |
| Qwen3:1.7b | Experimental language model |
| RAG | Knowledge-grounded AI generation |

## Project Structure

```text
StriveAI/
├── knowledge_base.py
├── embedding_model.py
├── vector_utils.py
├── validators.py
├── embedding_experiment.py
├── ollama_experiment.py
├── .gitignore
└── README.md
```

### Core Components

- `knowledge_base.py` — Information management, embedding storage, and semantic retrieval.
- `embedding_model.py` — Configurable embedding model and text encoding interface.
- `vector_utils.py` — Vector mathematics and cosine similarity.
- `validators.py` — Reusable input validation.
- `embedding_experiment.py` — Initial semantic retrieval experiments.
- `ollama_experiment.py` — Experimental grounded LLM generation.

## Development Roadmap

### Phase 1 — Semantic Retrieval Foundations

- [x] Text embeddings
- [x] Cosine similarity
- [x] Top-K retrieval
- [x] Local LLM experimentation
- [x] In-memory knowledge base
- [x] Information management
- [x] Modular architecture
- [x] Input validation
- [x] Structured retrieval results and comprehensive testing

### Phase 2 — AI Tutor and Information Ingestion

- [x] Modular LLM provider
- [ ] AI tutor orchestration
- [ ] Prompt construction and source attribution
- [ ] PDF ingestion
- [ ] Document chunking
- [ ] Structured source metadata
- [ ] Additional information sources
- [ ] Persistent knowledge storage

### Phase 3 — Learning and Comprehension Engine

- [ ] Topic and knowledge unit management
- [ ] AI-generated assessments
- [ ] Comprehension evaluation
- [ ] Individual knowledge mastery tracking
- [ ] Topic-level mastery calculations
- [ ] Knowledge gap identification
- [ ] Learning history

### Phase 4 — Adaptive Learning

- [ ] Spaced repetition
- [ ] Knowledge retention modeling
- [ ] Personalized review scheduling
- [ ] Adaptive assessment difficulty
- [ ] Learning recommendations

### Phase 5 — Application Development

- [ ] Backend API
- [ ] Persistent database
- [ ] User authentication
- [ ] Interactive learning interface
- [ ] Learning analytics dashboard
- [ ] Containerization and deployment

## Getting Started

Clone the repository and navigate to the project directory:

```bash
git clone <repository-url>
cd StriveAI
```

Create and activate a Python virtual environment:

```bash
python -m venv .venv
source .venv/bin/activate
```

Install the current dependencies:

```bash
pip install numpy sentence-transformers ollama
```

Install Ollama separately and download the experimental language model:

```bash
ollama pull qwen3:1.7b
```

Run the knowledge base or experimental RAG implementation:

```bash
python knowledge_base.py
python ollama_experiment.py
```

## Development Philosophy

StriveAI is being developed with an emphasis on:

- Separation of concerns
- Modular and maintainable architecture
- Model-independent interfaces
- Explainable information retrieval
- Source-grounded AI generation
- Human-centered learning
- Incremental development and testing

The project also serves as a hands-on exploration of artificial intelligence, machine learning, natural language processing, software architecture, and intelligent learning systems.

## Project Status

**Active development — Early prototype**

The semantic retrieval foundation has been implemented. Development is currently focused on building a reusable AI tutoring architecture before introducing personalized learning assessment, mastery tracking, and adaptive review capabilities.