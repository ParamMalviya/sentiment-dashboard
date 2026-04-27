# Sentiment Analysis Dashboard

A real-time sentiment analysis web app. Type any text, get an instant sentiment score and label (positive / negative / neutral), and track your analysis history — all powered by a FastAPI backend and a Streamlit frontend.

---

## Tech Stack

| Layer | Technology |
|---|---|
| Backend API | FastAPI + Uvicorn |
| Sentiment Engine | VADER (via NLTK) |
| Frontend UI | Streamlit |
| Data Validation | Pydantic v2 |
| Config Management | python-dotenv |
| Containerisation | Docker + Docker Compose (coming soon) |

---

## Project Structure

```
sentiment-dashboard/
├── backend/
│   ├── main.py          ← FastAPI app entry point
│   ├── router.py        ← API endpoints
│   ├── sentiment.py     ← VADER logic
│   ├── models.py        ← Pydantic schemas
│   ├── crud.py          ← Business logic layer
│   ├── config.py        ← Reads .env config
│   ├── middleware.py    ← Request timing logger
│   └── requirements.txt
├── frontend/
│   ├── app.py           ← Streamlit UI
│   └── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

---

## Running Locally

### 1. Clone the repo

```bash
git clone <your-repo-url>
cd sentiment-dashboard
```

### 2. Set up the backend

```bash
cd backend
python -m venv .venv
.venv\Scripts\Activate.ps1        # Windows
pip install -r requirements.txt
```

Copy `.env.example` to `.env` and fill in your values:

```
PORT=8000
HISTORY_LIMIT=10
```

Download the VADER lexicon (one-time):

```bash
python -c "import nltk; nltk.download('vader_lexicon')"
```

Start the backend:

```bash
uvicorn main:app --reload
```

Backend runs at `http://localhost:8000`
Interactive API docs at `http://localhost:8000/docs`

### 3. Set up the frontend

Open a new terminal:

```bash
cd frontend
python -m venv .venv
.venv\Scripts\Activate.ps1        # Windows
pip install -r requirements.txt
streamlit run app.py
```

Frontend runs at `http://localhost:8501`

---

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | `/analyze` | Analyse text, returns label + compound score |
| GET | `/history` | Returns past analysis history |

### Example request

```bash
curl -X POST http://localhost:8000/analyze \
  -H "Content-Type: application/json" \
  -d '{"text": "Today was a fantastic day"}'
```

### Example response

```json
{
  "compound_score": 0.6249,
  "label": "positive"
}
```

---

## How It Works

```
User types text in Streamlit
        ↓
Streamlit sends POST /analyze to FastAPI
        ↓
FastAPI validates input via Pydantic
        ↓
crud.py calls sentiment.py
        ↓
VADER scores the text (compound range: -1.0 to +1.0)
        ↓
Label assigned: ≥ 0.05 → positive, ≤ -0.05 → negative, else → neutral
        ↓
SentimentResponse returned to Streamlit
        ↓
Result displayed with colour-coded banner + score metric
```
