# 🚨 AI Incident Response Assistant

An AI-powered Incident Response Assistant built using **Python, Streamlit, LangChain, and Ollama**. The application analyzes incident log files using a Large Language Model (LLM) and automatically generates a structured incident investigation report with root cause analysis, severity level, recommended solutions, preventive measures, and confidence score.

---

## 📌 Project Overview

The AI Incident Response Assistant helps automate the initial stage of incident investigation by analyzing server or application log files.

Instead of manually reviewing lengthy logs, users can upload a log file, and the AI generates a detailed incident report within seconds. This project demonstrates how Large Language Models (LLMs) can be applied in **AIOps (Artificial Intelligence for IT Operations)** to reduce troubleshooting time and improve operational efficiency.

---

## ✨ Features

- Upload incident log files
- AI-powered incident analysis
- Root cause identification
- Severity classification
- Recommended solutions
- Preventive measures
- Confidence score
- Download incident report
- User-friendly Streamlit interface

---

## 🛠️ Tech Stack

- Python
- Streamlit
- LangChain
- Ollama
- Llama 3 / Qwen 2.5 (Local LLM)
- Python Dotenv

---

## 📂 Project Structure

```
Incident_Response_Assistant/
│
├── app.py                  # Main Streamlit application
├── llm.py                  # LLM configuration
├── prompts.py              # Prompt templates
├── utils.py                # Helper functions
├── requirements.txt        # Project dependencies
├── .env                    # Environment variables
│
├── logs/
│   └── sample.log          # Sample incident logs
│
├── reports/
│   └── incident_report.md  # Generated reports
│
└── README.md
```

---

# ⚙️ Installation

## 1. Download the Project

Download or copy the project folder to your local machine.

---

## 2. Create a Virtual Environment (Recommended)

### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

### Linux / macOS

```bash
python3 -m venv venv
source venv/bin/activate
```

---

## 3. Install Required Dependencies

```bash
pip install -r requirements.txt
```

---

## 4. Install Ollama

Download and install Ollama from:

https://ollama.com/download

Verify installation:

```bash
ollama --version
```

---

## 5. Download the Required LLM

Example:

```bash
ollama pull llama3
```

or

```bash
ollama pull qwen2.5
```

Use whichever model is configured in your application.

---

## 6. Configure Environment Variables

Create a `.env` file in the project directory.

Example:

```env
MODEL_NAME=llama3
```

or

```env
MODEL_NAME=qwen2.5
```

---

## 7. Run the Application

```bash
streamlit run app.py
```

After running the command, open your browser and visit:

```
http://localhost:8501
```

---

# 🚀 How It Works

1. User uploads an incident log file.
2. The application reads the log contents.
3. A prompt is generated using the log data.
4. LangChain sends the prompt to the Ollama LLM.
5. The LLM analyzes the incident.
6. A structured incident report is generated.
7. The report is displayed on the Streamlit interface.
8. Users can download the generated report.

---

# 📊 Output Report

The generated report contains:

- Incident Summary
- Root Cause Analysis
- Severity Level
- Recommended Solutions
- Preventive Measures
- Confidence Score

---

# 🔄 Application Workflow

```
             User Uploads Log File
                      │
                      ▼
              Read Log Contents
                      │
                      ▼
             Generate Prompt
                      │
                      ▼
          LangChain + Ollama LLM
                      │
                      ▼
        AI Incident Investigation
                      │
                      ▼
      Generate Structured Report
                      │
                      ▼
      Display & Download Report
```

---

# 📦 Requirements

- Python 3.10 or above
- Streamlit
- LangChain
- LangChain-Ollama
- Ollama
- python-dotenv

Install all dependencies using:

```bash
pip install -r requirements.txt
```

---

# 💡 Example Use Cases

- Server incident analysis
- Application error investigation
- DevOps monitoring
- Cloud infrastructure troubleshooting
- Security incident analysis
- IT Operations (AIOps)

---

# 🔮 Future Enhancements

- Support for PDF and TXT log files
- Integration with OpenAI, Gemini, and Claude
- Real-time log monitoring
- REST API support
- Incident history dashboard
- Multi-user authentication
- Email report generation
- Database integration

---

# 👨‍💻 Author
**Snehal Taware**
