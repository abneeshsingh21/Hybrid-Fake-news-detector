# 🔍 Hybrid Fake News Detector - Project Documentation

**Version:** 2.1.0  
**Last Updated:** November 30, 2025

---

## 📋 Executive Summary

The **Hybrid Fake News Detector** is an advanced misinformation detection system that combines statistical Machine Learning (ML) with Generative AI and real-time web verification. Unlike traditional systems that rely solely on text patterns, this project employs a **tri-layer verification approach**:

1.  **Ensemble ML Model**: Instantly analyzes linguistic patterns using 5 classifiers (Random Forest, Gradient Boosting, etc.).
2.  **Generative AI (Gemini)**: Provides explainable reasoning, identifying logical fallacies and emotional manipulation.
3.  **Web Verification (GNews)**: Cross-references claims against trusted global news sources in real-time.

This document provides a comprehensive guide to the system's architecture, installation, usage, and technical specifications.

---

## 🏗️ System Architecture

The system operates on a weighted decision-making logic:

```mermaid
graph TD
    A[User Input] --> B{Analysis Engine}
    B -->|Layer 1| C[ML Ensemble Model]
    B -->|Layer 2| D[Gemini AI Analyst]
    B -->|Layer 3| E[GNews Verifier]

    C -->|50% Weight| F[Aggregator]
    D -->|30% Weight| F
    E -->|20% Weight| F

    F --> G[Final Verdict]
    G --> H[Streamlit Dashboard]
```

### Core Components

- **Frontend**: Streamlit (Web Dashboard)
- **Backend**: Python, Scikit-learn, Spacy
- **AI Engine**: Google Gemini Pro API
- **External Data**: GNews API
- **Database**: SQLite (History & Feedback)

---

## ✨ Key Features

### 1. Advanced Detection Engine

- **Ensemble Classifier**: Combines Logistic Regression, SGD, LinearSVC, Random Forest, and Gradient Boosting.
- **Accuracy**: **96.46%** on unseen test data.
- **Text Analysis**: Utilizes TF-IDF vectorization (8,000 features) and Spacy for NLP tasks.

### 2. Explainable AI (XAI)

- **Gemini Integration**: Explains _why_ an article is Fake/Real.
- **Red Flag Detection**: Highlights suspicious phrases (e.g., "doctors don't want you to know").
- **Sensationalism Score**: Quantifies emotional manipulation in the text.

### 3. Real-Time Verification

- **Source Checking**: Validates claims against 19+ trusted domains (Reuters, BBC, AP).
- **Domain Reputation**: Automatically scores the credibility of cited sources.

### 4. Reporting & Analytics

- **Interactive Dashboard**: Visualizes trends, topic distribution, and recent history.
- **Automated Report Generation**: Generates a 50-page Word document (`.docx`) for project submission.
- **Batch Processing**: Analyzes bulk articles via CSV upload.

---

## 🚀 Installation Guide

### Prerequisites

- **OS**: Windows 10/11, macOS, or Linux
- **Python**: Version 3.10 or higher
- **API Keys**: Google Gemini API and GNews API

### Step-by-Step Setup

1.  **Clone/Download Repository**

    ```bash
    cd "c:\Users\lenovo\Desktop\fake news dector"
    ```

2.  **Create Virtual Environment**

    ```bash
    python -m venv .venv
    .venv\Scripts\Activate.ps1  # Windows
    # source .venv/bin/activate # Mac/Linux
    ```

3.  **Install Dependencies**

    > **CRITICAL**: This project requires specific versions to avoid binary incompatibility between `numpy` and `spacy`.

    ```bash
    pip install -r requirements.txt
    ```

    _Ensures `numpy>=2.0.0` and `spacy>=3.8.0` are installed._

4.  **Download Spacy Model**

    ```bash
    python -m spacy download en_core_web_sm
    ```

5.  **Configure API Keys**
    Open `app.py` and update the following lines:
    ```python
    GEMINI_API_KEY = "your_actual_gemini_key"
    GNEWS_API_KEY = "your_actual_gnews_key"
    ```

---

## 💻 Usage Guide

### 1. Running the Web Dashboard

Launch the application using the Streamlit module:

```bash
python -m streamlit run app.py
```

_Access the app at `http://localhost:8501`_

### 2. Generating the Project Report

To create the 50-page Major Project Report:

```bash
python generate_report.py
```

_Output: `Major_Project_Report.docx`_

### 3. Using the Dashboard

- **Analyze Tab**: Paste article text to get a verdict.
- **Batch Upload**: Upload a CSV file for bulk analysis.
- **Dashboard**: View system statistics and history.
- **Settings**: Toggle Dark Mode and adjust sensitivity.

---

## 🔧 Troubleshooting

### Common Issues & Fixes

#### 1. `ValueError: numpy.dtype size changed`

- **Cause**: Incompatibility between `numpy` 2.x and older `spacy` versions.
- **Fix**: Upgrade `spacy` to >= 3.8.0.
  ```bash
  pip install "spacy>=3.8.0" "numpy>=2.0.0" --upgrade
  ```

#### 2. `Error loading model: BitGenerator`

- **Cause**: The model was trained with `numpy` 2.x, but the environment is using `numpy` 1.x.
- **Fix**: Ensure `numpy` is version 2.0.0 or higher.

#### 3. Streamlit Command Not Found

- **Cause**: `streamlit` executable not in PATH.
- **Fix**: Run using `python -m streamlit ...`.

---

## 📂 Project Structure

```
fake news detector/
├── app.py                      # Main Application Entry Point
├── generate_report.py          # Report Generation Script
├── requirements.txt            # Dependency Definitions
├── README.md                   # Original Readme
├── PROJECT_DOCUMENTATION.md    # This File
├── analysis_history.db         # SQLite Database
├── Major_Project_Report.docx   # Generated Report
│
├── app_pages/                  # UI Components
│   ├── analyze_page.py
│   ├── batch_page.py
│   └── dashboard_page.py
│
├── models/                     # ML Models
│   ├── model.joblib
│   ├── tfidf.joblib
│   └── config.json
│
└── utils.py                    # Helper Functions
```

---

## 📊 Technical Specifications

### Model Details

- **Training Data**: 157,783 articles (ISOT, WELFake, Kaggle).
- **Features**: 8,000 TF-IDF n-grams (1-3).
- **Performance**:
  - Precision: 95.84%
  - Recall: 97.14%
  - F1-Score: 96.48%

### Technology Stack

- **Language**: Python 3.12
- **ML Framework**: Scikit-learn
- **NLP**: Spacy, NLTK
- **Web Framework**: Streamlit
- **APIs**: Google Generative AI, GNews
