# 🛡️ DeepShield

### AI-Powered Scam & Malicious URL Detection System

**DeepShield** is an AI-powered cybersecurity application designed to identify potentially malicious, suspicious, and safe URLs. It combines machine learning, URL analysis, blocklist checking, and Large Language Models (LLMs) to help users stay protected from online scams and phishing threats.

---

## 🚀 Features

- **URL Scanning:** Analyse submitted website URLs.
- **AI-Based Detection:** Uses a Hugging Face model for URL classification.
- **LLM-Powered Explanations:** Uses Ollama with Llama 3.2 (1B) to explain suspicious results.
- **Blocklist Checking:** Checks URLs against a local blocklist.
- **Risk Assessment:** Presents classification results to help users understand potential threats.
- **Interactive Dashboard:** React-based frontend for a user-friendly experience.
- **REST API:** FastAPI backend connects the frontend with the detection system.

## 🧠 AI Technologies

| Technology | Purpose |
|---|---|
| Hugging Face Transformers | Machine learning-based URL classification |
| Ollama | Local LLM inference |
| Llama 3.2 (1B) | Generates explanations |
| Python | Backend and detection logic |

## 🛠️ Tech Stack

| Layer | Technology |
|---|---|
| Frontend | React, Vite, JavaScript |
| Backend | Python, FastAPI |
| AI/ML | Hugging Face Transformers, Ollama |
| API | REST API |
| Containerisation | Docker |
| Version Control | Git, GitHub |

## 📁 Project Structure

```text
DeepShield/
│
├── backend/
│   ├── main.py
│   ├── ai.py
│   ├── model.py
│   ├── requirements.txt
│   ├── Dockerfile
│   └── blocklist.txt
│
├── deepshield-web/
│   ├── public/
│   ├── src/
│   ├── Dockerfile
│   ├── nginx.conf
│   ├── package.json
│   └── vite.config.js
│
├── my_extensions/
├── docker-compose.yml
├── blocklist.txt
└── README.md
```

## ⚙️ Installation and Setup

### Prerequisites

- Python 3.10 or above
- Node.js and npm
- Git
- Ollama

### 1. Clone the repository

```bash
git clone https://github.com/2415901429/Deepshield.git
cd Deepshield
```

### 2. Start the backend

```bash
cd backend
python -m venv venv
```

Activate the virtual environment on Windows:

```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Start FastAPI:

```bash
uvicorn main:app --reload --port 8001
```

Backend API documentation:

`http://127.0.0.1:8001/docs`

### 3. Configure Ollama

Install Ollama and download the model:

```bash
ollama pull llama3.2:1b
```

Start Ollama locally and configure `OLLAMA_URL` if necessary.

### 4. Start the frontend

Open another terminal:

```bash
cd deepshield-web
npm install
npm run dev
```

Open the local URL shown by Vite.

## 🔄 How DeepShield Works

1. The user submits a website URL.
2. The backend receives the URL through a REST API.
3. The detection system analyses the URL using the configured classification and checking logic.
4. Hugging Face provides the machine learning prediction.
5. Ollama generates a simple explanation for suspicious results.
6. The frontend presents the scan result to the user.

## 🔐 Security and Disclaimer

DeepShield is an assistive cybersecurity tool. Its predictions are not a guarantee that a website is safe or malicious. Users should independently verify websites before sharing personal information, passwords, or payment details.

## 🌟 Future Improvements

- Real-time threat intelligence integration.
- Browser extension integration.
- Scan history and analytics dashboard.
- Improved detection accuracy.
- Cloud deployment and scalability.

## 👩‍💻 Developed By

**Sharanya Ghosh**

DeepShield – Browse Smarter. Stay Safer. 🛡️

