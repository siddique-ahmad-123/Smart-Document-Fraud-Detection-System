<p align="center">
  <img src="https://img.shields.io/badge/Angular-18-DD0031?style=for-the-badge&logo=angular&logoColor=white" />
  <img src="https://img.shields.io/badge/Spring%20Boot-3.3-6DB33F?style=for-the-badge&logo=springboot&logoColor=white" />
  <img src="https://img.shields.io/badge/Flask-Python-3776AB?style=for-the-badge&logo=flask&logoColor=white" />
  <img src="https://img.shields.io/badge/Docker-Compose-2496ED?style=for-the-badge&logo=docker&logoColor=white" />
  <img src="https://img.shields.io/badge/Tesseract-OCR-FF6F00?style=for-the-badge&logo=google&logoColor=white" />
</p>

<h1 align="center">🛡️ Smart Document Fraud Detection System</h1>

<p align="center">
  <b>An AI-powered microservices application that analyzes documents and text for fraud indicators using OCR, keyword detection, pattern validation, and intelligent scoring.</b>
</p>

<p align="center">
  <a href="#-features">Features</a> •
  <a href="#️-architecture">Architecture</a> •
  <a href="#-tech-stack">Tech Stack</a> •
  <a href="#-quick-start">Quick Start</a> •
  <a href="#-api-reference">API Reference</a> •
  <a href="#-fraud-detection-logic">Detection Logic</a> •
  <a href="#-screenshots">Screenshots</a>
</p>

---

## ✨ Features

| Feature | Description |
|---------|-------------|
| 📝 **Text Analysis** | Paste any document text and get instant fraud detection |
| 📁 **File Upload** | Upload PDF, PNG, JPG, TIFF, BMP files for automated OCR + analysis |
| 🎯 **Fraud Score** | Real-time score (0–100) with Low / Medium / High risk classification |
| 📊 **Score Breakdown** | Visual breakdown by category — keywords, dates, patterns, OCR |
| 🔍 **Keyword Highlighting** | Suspicious words highlighted directly in the analyzed text |
| 📋 **Analysis History** | View recent analysis results stored in the database |
| 🐳 **Dockerized** | One-command deployment with Docker Compose |
| 📱 **Responsive UI** | Modern dark-themed interface that works on all devices |

---

## 🏗️ Architecture

```
┌─────────────────┐     ┌──────────────────┐     ┌──────────────────────┐
│                 │     │                  │     │                      │
│   Angular 18    │────▶│  Spring Boot 3.3 │────▶│  Flask + Python ML   │
│   (Port 4200)   │◀────│  (Port 8080)     │◀────│  (Port 5000)         │
│                 │     │                  │     │                      │
│  • Text Input   │     │  • REST API      │     │  • Keyword Detection │
│  • File Upload  │     │  • WebClient     │     │  • Date Validation   │
│  • Score UI     │     │  • JPA/Hibernate │     │  • Pattern Analysis  │
│  • History      │     │  • Error Handler │     │  • OCR (Tesseract)   │
│                 │     │                  │     │  • Scoring Engine    │
└─────────────────┘     └──────────────────┘     └──────────────────────┘
                               │
                        ┌──────┴──────┐
                        │  SQL Server │
                        │  / H2 (dev) │
                        └─────────────┘
```

---

## 🛠 Tech Stack

| Layer | Technology | Purpose |
|-------|-----------|---------|
| **Frontend** | Angular 18, TypeScript, CSS | User interface with text/file input |
| **Backend** | Spring Boot 3.3, Java 17, Maven | REST API gateway, database persistence |
| **ML Service** | Python 3.11, Flask, Gunicorn | Fraud detection engine |
| **OCR** | Tesseract, Pillow, PyPDF2 | Text extraction from images & PDFs |
| **Database** | SQL Server / H2 (dev) | Stores analysis history |
| **DevOps** | Docker, Docker Compose, Nginx | Containerized deployment |

---

## 🚀 Quick Start

### Option 1: Docker (Recommended)

```bash
# Clone the repository
git clone https://github.com/YOUR_USERNAME/SmartDocument_FraudDetectionSystem.git
cd SmartDocument_FraudDetectionSystem

# Start all services
docker-compose up --build
```

Open **http://localhost:4200** — done!

### Option 2: Run Locally

#### Prerequisites
- Node.js 18+ & npm
- Java 17+ & Maven
- Python 3.9+
- Tesseract OCR *(optional, for image analysis)*

#### 1️⃣ ML Service (Port 5000)
```bash
cd ml-service
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

#### 2️⃣ Backend (Port 8080)
```bash
cd backend
mvn spring-boot:run
```

#### 3️⃣ Frontend (Port 4200)
```bash
cd frontend
npm install
npx ng serve
```

Open **http://localhost:4200**

---

## 📁 Project Structure

```
SmartDocument_FraudDetectionSystem/
│
├── frontend/                         # Angular 18 SPA
│   ├── src/
│   │   ├── app/
│   │   │   ├── app.component.*       # Main UI (text input, file upload, results)
│   │   │   ├── models/               # TypeScript interfaces
│   │   │   └── services/             # HTTP service layer
│   │   ├── environments/             # Dev & Prod API config
│   │   ├── index.html
│   │   └── styles.css                # Global dark theme
│   ├── nginx.conf                    # Nginx reverse proxy (Docker)
│   ├── Dockerfile
│   └── package.json
│
├── backend/                          # Spring Boot 3.3
│   ├── src/main/java/com/frauddetection/
│   │   ├── controller/               # REST endpoints
│   │   ├── service/                  # Business logic + ML integration
│   │   ├── model/                    # DTOs + JPA entities
│   │   ├── repository/               # Data access layer
│   │   ├── config/                   # CORS + WebClient config
│   │   └── exception/                # Global error handler
│   ├── src/main/resources/
│   │   ├── application.properties    # Main config (SQL Server)
│   │   └── application-sqlserver.properties
│   ├── Dockerfile
│   └── pom.xml
│
├── ml-service/                       # Python ML Engine
│   ├── app.py                        # Flask API server
│   ├── fraud_detector.py             # Core detection algorithms
│   ├── notebooks/
│   │   └── fraud_detection_experiment.ipynb  # Jupyter experimentation
│   ├── requirements.txt
│   └── Dockerfile
│
├── docker-compose.yml                # Multi-container orchestration
├── .gitignore
└── README.md
```

---

## 📡 API Reference

### Spring Boot Backend (`localhost:8080`)

| Method | Endpoint | Body | Description |
|--------|----------|------|-------------|
| `POST` | `/api/analyze/text` | `{ "text": "..." }` | Analyze text for fraud |
| `POST` | `/api/analyze/file` | `multipart/form-data` | Analyze uploaded document |
| `GET` | `/api/results` | — | Get recent analysis history |
| `GET` | `/api/health` | — | Health check |

### Flask ML Service (`localhost:5000`)

| Method | Endpoint | Body | Description |
|--------|----------|------|-------------|
| `POST` | `/analyze` | `{ "text": "..." }` or `multipart file` | Run fraud detection |
| `GET` | `/health` | — | Health check |

### Sample Response

```json
{
  "fraud": true,
  "score": 70,
  "risk": "High",
  "reasons": [
    "Suspicious keywords detected: fake, tampered",
    "Invalid date found: 13/45/2099",
    "Unrealistic monetary value detected: 999999999"
  ],
  "details": {
    "keyword_score": 30,
    "pattern_score": 20,
    "date_score": 20,
    "ocr_score": 0
  }
}
```

---

## 🧠 Fraud Detection Logic

The ML engine combines **4 independent detection layers**, each contributing a weighted score:

### Detection Layers

| # | Layer | Max Score | What It Catches |
|---|-------|----------|-----------------|
| 1 | **Keyword Detection** | 30 | Fraud-related terms: *fake, tampered, forged, counterfeit, fabricated, altered, manipulated, fraudulent* |
| 2 | **Date Validation** | 20 | Invalid dates (month > 12), unrealistic years, future dates in financial docs |
| 3 | **Pattern Analysis** | 20 | Unrealistic salary/amounts (>$10M), impossible ages, repeated characters, mixed-script homoglyph attacks |
| 4 | **OCR Consistency** | 30 | OCR artifacts (`||||`, `_____`), blank/redacted documents, excessive empty lines |

### Risk Classification

| Score Range | Risk Level | Action |
|-------------|-----------|--------|
| 0 – 29 | 🟢 **Low** | Document appears clean |
| 30 – 59 | 🟡 **Medium** | Review recommended |
| 60 – 100 | 🔴 **High** | Strong fraud indicators detected |

---

## 🧪 Sample Test Cases

### ✅ Test 1: Clean Document → Low Risk (Score: 0)
```bash
curl -X POST http://localhost:8080/api/analyze/text \
  -H "Content-Type: application/json" \
  -d '{"text": "EMPLOYMENT CERTIFICATE. This is to certify that John Smith has been employed at ABC Corporation since 2020. Salary: $120,000 per annum."}'
```

### ⚠️ Test 2: Suspicious Document → High Risk (Score: 70)
```bash
curl -X POST http://localhost:8080/api/analyze/text \
  -H "Content-Type: application/json" \
  -d '{"text": "This document has been edited and tampered with. Employee salary: $999,999,999. Date of Issue: 13/45/2099. This is a fake certificate."}'
```

### 🟡 Test 3: Medium Risk (Score: ~50)
```bash
curl -X POST http://localhost:8080/api/analyze/text \
  -H "Content-Type: application/json" \
  -d '{"text": "BANK STATEMENT. Total Amount: $15,000,000. There seems to be a mismatch in the transaction records."}'
```

---

## 🐳 Docker Services

| Container | Image | Port | Description |
|-----------|-------|------|-------------|
| `fraud-frontend` | Nginx + Angular | `4200:80` | Serves UI + proxies API calls |
| `fraud-backend` | Eclipse Temurin 17 | `8080:8080` | Spring Boot REST API |
| `fraud-ml-service` | Python 3.11 + Tesseract | `5000:5000` | ML fraud detection engine |

```bash
docker-compose up --build     # Build & start all
docker-compose down           # Stop all
docker-compose logs -f        # View logs
```

---

## 🗄️ Database

**Table: `analysis_results`**

| Column | Type | Description |
|--------|------|-------------|
| `id` | BIGINT (PK) | Auto-increment primary key |
| `input_text` | TEXT | Analyzed text (truncated to 500 chars) |
| `file_name` | VARCHAR | Uploaded file name |
| `fraud` | BIT | Whether fraud was detected |
| `score` | INT | Fraud score (0–100) |
| `risk` | VARCHAR | Risk level (Low / Medium / High) |
| `reasons` | TEXT | Detected issues |
| `analyzed_at` | DATETIME | Timestamp of analysis |

- **Docker**: Uses H2 in-memory database
- **Local**: Configurable — SQL Server or H2 via `application.properties`

---

## 📓 Jupyter Notebook

Experiment with the fraud detection algorithms interactively:

```bash
cd ml-service
pip install jupyter
jupyter notebook notebooks/fraud_detection_experiment.ipynb
```

The notebook covers:
1. Keyword detection with weighted scoring
2. Date validation and edge cases
3. Pattern analysis for unrealistic values
4. OCR artifact detection
5. Combined analysis with test cases

---

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit changes (`git commit -m 'Add amazing feature'`)
4. Push to branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

---

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

---

<p align="center">
  Built with ❤️ for portfolio showcase — Microservices • AI/ML • Full Stack
</p>
