# 🏥 MediLink: Smart Personal Health & Wellness Companion

![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![Streamlit](https://img.shields.io/badge/Streamlit-1.32%2B-red)
![Real-World-Impact](https://img.shields.io/badge/Impact-Healthcare-green)

**MediLink** is a comprehensive health management system designed to bridge the gap between patient data collection and clinical review. It allows individuals to track their vitals, manage medication schedules, and generate professional PDF reports for their healthcare providers.

## 🌟 Real-World Problem & Solution
**The Problem:** Patients with chronic conditions (Hypertenstion, Diabetes) often struggle to maintain a clean record of their daily vitals and medication adherence. Incomplete records lead to less accurate diagnoses during doctor visits.

**The Solution:** MediLink provides a sleek, easy-to-use dashboard that stores health data locally (using SQLite) and visualizes trends. It empowers users to take control of their health data with professional-grade tools.

## 🚀 Key Features
- **📊 Interactive Dashboard:** Visualize Blood Pressure and Pulse trends with Plotly charts.
- **💊 Medicine Cabinet:** Schedule dosages, frequencies, and timing for all medications.
- **📈 Vitals Tracker:** Log Systolic/Diastolic BP, Heart Rate, and Weight in seconds.
- **📋 Symptom Logger:** Record daily symptoms and their severity (1-10 scale).
- **📄 Clinical Report Export:** One-click PDF generation to summarize data for doctor consultations.
- **🔒 Privacy First:** All data is stored locally in an encrypted-ready SQLite database.

## 🛠️ Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/your-username/medilink-health-hub.git
   cd medilink-health-hub
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application**
   ```bash
   streamlit run app.py
   ```

## 🏗️ Project Architecture
```
MediLink/
├── app.py             # Main Streamlit Dashboard
├── database.py        # SQLite Database Engine
├── utils_reports.py   # PDF Generation Logic
├── requirements.txt   # Dependency List
└── README.md          # Project Documentation
```

## 🧪 Future Roadmap
- [ ] Integration with Wearable APIs (Apple Health/Google Fit)
- [ ] AI-Powered Symptom Checking using LLMs
- [ ] Multi-user profile support

---
**Disclaimer:** *This application is for informational purposes only and does not constitute medical advice.*
