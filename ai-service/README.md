# PhishGuard AI Service

Python FastAPI microservice for URL phishing detection using machine learning.

## Setup

### 1. Create Virtual Environment

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Run the Service

```bash
python app.py
```

Or using uvicorn directly:
```bash
uvicorn app:app --host 0.0.0.0 --port 8000 --reload
```

The service will be available at `http://localhost:8000`

## API Endpoints

### POST /predict
Predict URL risk level.

**Request:**
```json
{
  "url": "https://example.com"
}
```

**Response:**
```json
{
  "riskLevel": "medium",
  "score": 45,
  "explanation": "URL requires caution due to moderate risk indicators."
}
```

### GET /health
Health check endpoint.

## TODO: ML Model Integration

1. Train ML model on phishing URL dataset
2. Save model to file (e.g., `model.pkl`)
3. Create `model.py` with feature extraction and inference
4. Update `app.py` to use real model instead of mock predictions

