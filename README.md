# Cognix Queue

### Event-Driven AI Task Orchestrator

Cognix Queue is an asynchronous AI orchestration platform designed to simulate how modern AI systems process, evaluate, and store tasks behind the scenes.

Instead of a simple:

```text
User → AI → Response
```

Cognix Queue introduces a production-style pipeline:

```text
User
 ↓
Task API
 ↓
Redis Queue
 ↓
Async Workers
 ↓
AI Processing
 ↓
Reflection Engine
 ↓
Semantic Memory Store
 ↓
Live Dashboard
```

The goal of this project was not to build another chatbot, but to understand the architecture behind scalable AI systems:

* async task execution
* distributed workers
* orchestration pipelines
* reflection systems
* semantic memory
* real-time observability

---

# Features

## Async AI Task Processing

Tasks are submitted through FastAPI and pushed into a Redis queue for asynchronous execution.

Supported task lifecycle:

* Pending
* Processing
* Completed
* Failed

---

## Worker-Based Architecture

Dedicated RQ workers consume queued jobs and process tasks independently from the API layer.

This allows:

* non-blocking execution
* scalable processing
* distributed task handling

---

## Reflection Engine

After generating outputs, the system evaluates:

* importance score
* category
* memory worthiness

This creates a lightweight cognitive workflow where the system reflects on its own outputs before storing them.

---

## Semantic Memory System

Important outputs are stored using pgvector embeddings inside PostgreSQL.

This enables:

* semantic retrieval
* contextual memory
* meaning-based search

---

## Live Operations Dashboard

Frontend dashboard for monitoring:

* task states
* worker activity
* task categories
* execution flow

The dashboard visualizes the orchestration pipeline in real time.

---

# Tech Stack

## Backend

* FastAPI
* Python

## Queue & Workers

* Redis (upstash)
* RQ (Redis Queue)

## Database

* PostgreSQL
* pgvector

## AI

* Cohere API

## Frontend

* Vanilla HTML
* JavaScript

---

# Architecture

```text
Frontend Dashboard
        ↓
     FastAPI
        ↓
   Redis Queue
        ↓
     RQ Workers
        ↓
   AI Processing
        ↓
 Reflection Engine
        ↓
 PostgreSQL + pgvector
```

---

# Current Features

* Async task orchestration
* Redis queue integration
* Worker-based execution
* Reflection pipeline
* Semantic memory storage
* pgvector embeddings
* Task lifecycle tracking
* Live dashboard monitoring

---

# Future Improvements

* Semantic search interface
* Real-time streaming responses
* Multi-worker scaling
* Dockerized deployment
* Observability metrics
* Task retries
* Priority queues
* Agent routing
* Multi-model orchestration

---

# Getting Started

## Clone Repository

```bash
git clone https://github.com/yourusername/cognix-queue.git
cd cognix-queue
```

---

## Backend Setup

```bash
python -m venv venv
```

Activate virtual environment:

### Windows

```bash
venv\Scripts\activate
```

### Mac/Linux

```bash
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Run FastAPI Server

```bash
uvicorn app.main:app --reload
```

---

## Run Worker

```bash
rq worker tasks
```


---

# Why This Project?

This project was built to learn how modern AI systems are structured beyond simple API calls.

The focus was understanding:

* orchestration
* async architecture
* queues
* worker systems
* memory pipelines
* observability

Rather than treating AI as a single response generator, Cognix Queue treats AI as a coordinated system of moving components.

---

# Screenshots

<img width="1896" height="980" alt="image" src="https://github.com/user-attachments/assets/e3fe1c85-39ee-4b32-a4e9-5101e4c73618" />
<img width="1878" height="978" alt="image" src="https://github.com/user-attachments/assets/cba37698-df4a-4e6e-b456-5418ae3aa5d0" />
<img width="1917" height="856" alt="image" src="https://github.com/user-attachments/assets/ca3e615f-d754-4f85-969f-a7b80eb839b3" />

---

# License

MIT License

---

# Author

Built with curiosity, caffeine, and an unreasonable number of terminal logs. Humanity keeps inventing distributed systems instead of resting.
