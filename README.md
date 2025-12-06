# PhishGuard AI

A full-stack AI-powered phishing URL detection system with a modern web interface, RESTful backend API, and machine learning microservice.

## 🎯 Overview

PhishGuard AI is a comprehensive solution for detecting malicious URLs using machine learning. The system consists of three main components:

- **Frontend**: Modern React-based web application with real-time URL scanning
- **Backend**: Node.js/Express API server that orchestrates requests
- **AI Service**: Python FastAPI microservice with trained ML model for phishing detection

## 🏗️ Architecture

```
┌─────────────┐      ┌─────────────┐      ┌─────────────┐
│   Frontend  │─────▶│   Backend   │─────▶│ AI Service │
│  (React)    │      │  (Express)  │      │  (FastAPI) │
│  Port 5173  │      │  Port 5000  │      │  Port 8000 │
└─────────────┘      └─────────────┘      └─────────────┘
```

## ✨ Features

- 🔍 **Real-time URL Scanning**: Instant phishing detection for any URL
- 🤖 **ML-Powered Analysis**: Trained machine learning model for accurate predictions
- 📊 **Risk Assessment**: Detailed risk scores (0-100) with explanations
- 🛡️ **Whitelist Protection**: Known safe domains automatically trusted
- 📈 **Dashboard Analytics**: Visual statistics and recent scan history
- 🎨 **Modern UI**: Beautiful, responsive interface built with React and Tailwind CSS
- ⚡ **Fast API**: Low-latency predictions with proper error handling

## 🚀 Quick Start

### Prerequisites

- **Node.js** (v18 or higher)
- **Python** (v3.8 or higher)
- **npm** or **yarn**

### 1. Clone the Repository

```bash
git clone <repository-url>
cd "ml pro"
```

### 2. Set Up AI Service (Python)

```bash
cd ai-service

# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Train the model (optional, if you have training data)
python train_model.py

# Start the AI service
python app.py
```

The AI service will run on `http://localhost:8000`

### 3. Set Up Backend (Node.js)

```bash
cd backend

# Install dependencies
npm install

# Start the backend server
npm start
```

The backend will run on `http://localhost:5000`

### 4. Set Up Frontend (React)

```bash
cd frontend

# Install dependencies
npm install

# Start the development server
npm run dev
```

The frontend will run on `http://localhost:5173`

## 📁 Project Structure

```
ml pro/
├── ai-service/          # Python ML microservice
│   ├── app.py          # FastAPI application
│   ├── model.py        # ML model and feature extraction
│   ├── train_model.py  # Model training script
│   ├── models/         # Trained model files
│   ├── data/           # Training datasets
│   └── requirements.txt
│
├── backend/            # Node.js API server
│   ├── src/
│   │   ├── server.js          # Express server
│   │   ├── controllers/       # Request handlers
│   │   ├── services/          # Business logic
│   │   ├── routes/            # API routes
│   │   └── models/            # Data models
│   └── package.json
│
└── frontend/           # React web application
    ├── src/
    │   ├── components/        # React components
    │   ├── pages/             # Page components
    │   ├── lib/               # Utilities and API clients
    │   └── hooks/             # Custom React hooks
    └── package.json
```

## 🔌 API Endpoints

### AI Service (Port 8000)

#### `POST /predict`
Predict URL phishing risk.

**Request:**
```json
{
  "url": "https://example.com"
}
```

**Response:**
```json
{
  "riskLevel": "safe",
  "score": 15,
  "explanation": "Model: URL appears safe."
}
```

#### `GET /health`
Health check endpoint.

**Response:**
```json
{
  "status": "healthy",
  "modelLoaded": true
}
```

### Backend API (Port 5000)

#### `POST /api/scan-url`
Scan a URL for phishing risk.

**Request:**
```json
{
  "url": "https://example.com"
}
```

**Response:**
```json
{
  "id": "scan-1234567890",
  "url": "https://example.com",
  "riskLevel": "safe",
  "score": 15,
  "explanation": "Model: URL appears safe.",
  "isSafe": true,
  "timestamp": "2025-01-XX...",
  "aiPrediction": {
    "modelVersion": "phishguard-v1.0.0",
    "confidence": 0.15
  }
}
```

#### `GET /api/recent-scans`
Get recent scan history.

#### `GET /api/dashboard-stats`
Get dashboard statistics.

## 🧠 Machine Learning Model

The ML model uses Logistic Regression with the following features:

- URL length
- Number of digits
- Special characters count
- Number of dots
- Presence of @ symbol
- Presence of hyphens
- IP address detection
- Suspicious keywords count
- Domain length
- Subdomain length
- HTTPS usage

### Training the Model

1. Prepare a CSV dataset with columns: `url`, `label` (0=safe, 1=phishing)
2. Place it in `ai-service/data/phishing_dataset.csv`
3. Run the training script:

```bash
cd ai-service
python train_model.py
```

The trained model will be saved to `ai-service/models/`

### Whitelisted Domains

The following domains are automatically marked as safe:
- YouTube, Google, GitHub, Microsoft, Apple
- Amazon, Facebook, Twitter, LinkedIn, Instagram
- And 20+ other major trusted domains

## 🛠️ Technology Stack

### Frontend
- **React 18** - UI framework
- **TypeScript** - Type safety
- **Vite** - Build tool
- **Tailwind CSS** - Styling
- **shadcn/ui** - UI components
- **React Router** - Routing

### Backend
- **Node.js** - Runtime
- **Express** - Web framework
- **CORS** - Cross-origin support

### AI Service
- **Python 3.8+** - Language
- **FastAPI** - Web framework
- **scikit-learn** - Machine learning
- **pandas** - Data processing
- **numpy** - Numerical computing
- **joblib** - Model serialization
- **tldextract** - Domain parsing

## 🔧 Configuration

### Environment Variables

#### Backend (.env)
```env
PORT=5000
AI_SERVICE_URL=http://localhost:8000
```

#### AI Service
No environment variables required. Model paths are configured in `model.py`.

## 🧪 Testing

### Test Model Predictions

```bash
cd ai-service
python test_prediction.py
```

This will test the model with various URLs and display predictions.

## 📝 Development

### Running in Development Mode

**AI Service:**
```bash
cd ai-service
uvicorn app:app --host 0.0.0.0 --port 8000 --reload
```

**Backend:**
```bash
cd backend
npm run dev  # Uses --watch flag for auto-reload
```

**Frontend:**
```bash
cd frontend
npm run dev  # Vite dev server with HMR
```

## 🐛 Troubleshooting

### Model Not Loading
- Ensure model files exist in `ai-service/models/`
- Check that `phishguard_model.joblib` and `phishguard_scaler.joblib` are present
- If missing, train the model using `train_model.py`

### Backend Can't Connect to AI Service
- Verify AI service is running on port 8000
- Check `AI_SERVICE_URL` in backend `.env` file
- Ensure CORS is enabled in AI service

### Frontend Not Showing Predictions
- Check browser console for errors
- Verify backend is running on port 5000
- Ensure all three services are running

## 📄 License

ISC

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📧 Support

For issues and questions, please open an issue on the repository.

---

**Built with ❤️ using React, Node.js, and Python**

