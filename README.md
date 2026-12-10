# AI Surveillance Analytics Platform

A modular, GPU-accelerated real-time face recognition and analytics system.

---

## Features

- YOLOv8 Face Detection
- ArcFace Embeddings (ONNX)
- FAISS Identity Recognition
- Multi-camera support
- Analytics engine (dwell time, re-entry, heatmap)
- FastAPI backend
- Static monitoring dashboard
- GPU acceleration (RTX ready)

---

## Architecture

Core → Analytics → Services → API → Dashboard

See: docs/architecture.md

---

## Quick Start

Install dependencies:

pip install -r requirements.txt

Download models:

python -m scripts.download_models

Create database tables:

python -c "from database.base import Base; from database.session import engine; Base.metadata.create_all(bind=engine)"

Run server:

python -m uvicorn app.main:app --reload

Open:
http://127.0.0.1:8000

---

## GPU Support

Test GPU:

python -m scripts.benchmark_gpu

---

## Tests

python -m pytest

---

## License

MIT