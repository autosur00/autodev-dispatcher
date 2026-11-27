# AutoDev B2B Lead & Automation Dispatcher (Turnkey Micro-SaaS Kit)

> **License**: Commercial Developer License (Use for personal projects or client client work)  
> **Version**: 1.0.0  
> **Tech Stack**: Python 3.12, FastAPI, Pydantic, Uvicorn, Pytest  

---

## ⚡ What is AutoDev Dispatcher?
AutoDev Dispatcher is an enterprise-grade, lightweight Micro-SaaS template designed for B2B agencies, indie hackers, and growth teams. It automates:
1. Target lead scoring and data ingestion.
2. Ultra-personalized cold outreach pitches generated in milliseconds.
3. Turnkey API endpoints ready to connect with Stripe, LemonSqueezy, or Polar.sh.
4. 100% test coverage with zero external infrastructure overhead.

---

## 🚀 Quick Setup & Run

### 1. Requirements
- Python 3.10+ (Recommended Python 3.12)

### 2. Installation
```bash
# Clone or unzip this package
cd autodev-dispatcher

# Create virtual environment
python -m venv .venv

# Activate environment
# On Windows:
.venv\Scripts\activate
# On Linux/macOS:
source .venv/bin/activate

# Install dependencies
pip install fastapi uvicorn pydantic pytest
```

### 3. Run Development Server
```bash
uvicorn app.main:app --reload --port 8000
```
Interactive API docs are instantly available at: `http://localhost:8000/docs`

### 4. Run Automated Test Suite
```bash
pytest -v
```

---

## 🛠️ API Reference

### `POST /api/v1/generate-leads`
Generates hyper-tailored pitch templates and potential revenue estimation based on industry and target role.

**Request Payload:**
```json
{
  "industry": "FinTech",
  "target_role": "VP of Engineering",
  "company_size": "20-100"
}
```

**Response Payload:**
```json
{
  "status": "success",
  "leads_generated": 25,
  "pitch_template": "Hello VP of Engineering, we observed strong growth in FinTech and prepared an automated pipeline to double your qualified meetings.",
  "estimated_revenue_potential": 1250.0
}
```

---

## 💳 Monetization Ready
Easily add your paywall middleware or webhook secret in `app/config.py`.
Deploy in 1-click to **Railway**, **Render**, **Fly.io**, or **Vercel**.
