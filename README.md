# AI-Driven News Intelligence & Predictive Analytics Platform 🤖📊

A production-grade, end-to-end Python pipeline that ingests unstructured tech industry news streams, extracts structured insights using Generative AI, logs analytics to a relational SQL engine, and calculates rolling machine learning trajectories visualized in an interactive web interface.

## 🏗️ System Architecture Workflow
1. **Data Ingestion:** `ingest_news.py` polls live streams and serializes raw text files into a landing Data Lake.
2. **AI Enrichment:** `process_news.py` targets `gemini-2.5-flash` using strict Pydantic parsing models to extract companies (entities) and calculate sentiment profiles.
3. **Structured Storage:** `load_to_database.py` processes data payloads into an SQLite relational schema.
4. **Predictive Modeling:** `ml_analytics.py` executes an algorithmic Ordinary Least Squares (OLS) Linear Regression over a Weighted Moving Average feature space to forecast trend lines.
5. **Interactive Interface:** `app.py` delivers an executive-level browser application built with Streamlit.

## 🛠️ Tech Stack & Libraries Used
- **Language:** Python 3.11+
- **Artificial Intelligence:** Google GenAI SDK (`gemini-2.5-flash`)
- **Data Validation & Typing:** Pydantic (Structured Outputs)
- **Database Engine:** SQL / SQLite3
- **Data Analytics:** Pandas, NumPy
- **Interactive Web UI:** Streamlit
- **Data Visualization:** Matplotlib

## 🚦 Quick Start Guide

### 1. Clone the Workspace & Initialize Environment
```bash
git clone [https://github.com/Ramreddy-chada/news-intelligence-platform.git](https://github.com/Ramreddy-chada/news-intelligence-platform.git)
cd news-intelligence-platform
python -m venv venv
source venv/bin/activate  # On Windows use: venv\Scripts\activate
pip install google-genai pydantic streamlit pandas matplotlib