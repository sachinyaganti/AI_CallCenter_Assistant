# 📞 AI Call Center Assistant

<div align="center">

![Python](https://img.shields.io/badge/Python-3.13-blue?logo=python)
![Streamlit](https://img.shields.io/badge/Streamlit-Frontend-red?logo=streamlit)
![Groq](https://img.shields.io/badge/Groq-LLM-black)
![AI](https://img.shields.io/badge/AI-Powered-success)
![License](https://img.shields.io/badge/License-MIT-green)

### 🚀 AI-Powered Customer Call Summarization & Next Best Action Recommendation

Transform customer call transcripts into actionable business insights using Large Language Models (LLMs), Entity Extraction, Sentiment Analysis, and AI-driven recommendations.

</div>

---

# 📌 Overview

AI Call Center Assistant is an intelligent application that automates customer support transcript analysis.

Instead of manually reviewing lengthy conversations, the application instantly generates:

- 📄 Call Summary
- 😊 Customer Sentiment
- 🎯 Customer Intent
- ⚠️ Key Issues
- 📋 Recommended Next Best Actions
- 🪪 Entity Extraction

The system leverages **Groq's Llama 3.3 70B model** for high-speed AI inference, making customer support faster and more efficient.

---

# 🎥 Live Demo

### 🌐 Live Application

> 

```
```

*https://aicallcenterassistant-zau4qusjlykvqgmsh7jxr5.streamlit.app/*

---

# 📷 Screenshots

## Home Page

![Home](assets/home.png)

---

## AI Analysis

![Analysis](assets/analysis.png)

---

## Entity Extraction

![Entities](assets/entities.png)

---

# ✨ Features

## 📂 Transcript Upload

Supports

- TXT
- PDF
- DOCX

---

## 🧹 Intelligent Text Cleaning

Automatically removes

- Extra spaces
- Blank lines
- Invalid characters
- Formatting issues
- Noise

---

## 📊 Transcript Statistics

Displays

- Character Count
- Word Count
- Line Count
- Sentence Count

---

## 🤖 AI Call Analysis

Automatically generates

- Call Summary
- Customer Intent
- Customer Sentiment
- Priority Level
- Key Issues
- Recommended Actions

---

## 🪪 Entity Extraction

Extracts

- Customer Name
- Product
- Order ID
- Phone Number
- Email
- Company
- Date
- Location

---

## 📥 Download Report

Download AI-generated analysis as JSON.

---

# 🏗 System Architecture

```text
                        +------------------------+
                        |   Customer Transcript  |
                        +-----------+------------+
                                    |
                                    ▼
                     +-----------------------------+
                     |  TXT / PDF / DOCX Reader    |
                     +-------------+---------------+
                                   |
                                   ▼
                     +-----------------------------+
                     |      Text Cleaning          |
                     +-------------+---------------+
                                   |
                                   ▼
                     +-----------------------------+
                     |      Groq LLM API           |
                     |  Llama 3.3 70B Versatile    |
                     +-------------+---------------+
                                   |
                +------------------+------------------+
                |                  |                  |
                ▼                  ▼                  ▼
         Call Summary       Entity Extraction   Sentiment
                |                  |                  |
                +------------------+------------------+
                                   |
                                   ▼
                     +-----------------------------+
                     | Next Best Action Generator  |
                     +-------------+---------------+
                                   |
                                   ▼
                     +-----------------------------+
                     |      Streamlit Dashboard    |
                     +-----------------------------+
```

---

# 📂 Project Structure

```
AI_CallCenter_Assistant/
│
├── app.py
├── requirements.txt
├── README.md
├── .env
│
├── backend/
│   ├── llm_client.py
│   ├── summarizer.py
│   ├── entities.py
│   ├── prompts.py
│   └── entity_prompt.py
│
├── utils/
│   ├── file_loader.py
│   ├── text_cleaner.py
│   └── pdf_generator.py
│
├── reports/
│
├── assets/
│
└── sample_data/
```

---

# 🛠 Tech Stack

## Frontend

- Streamlit

## Backend

- Python

## AI

- Groq API
- Llama 3.3 70B

## NLP

- spaCy
- Regular Expressions

## File Processing

- PyPDF
- python-docx

## Environment

- python-dotenv

---

# ⚙ Installation

Clone the repository

```bash
git clone https://github.com/yourusername/AI_CallCenter_Assistant.git

cd AI_CallCenter_Assistant
```

Create Virtual Environment

```bash
python -m venv venv
```

Activate

### Windows

```bash
venv\Scripts\activate
```

### Linux / Mac

```bash
source venv/bin/activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

# 🔑 Configure API

Create

```
.env
```

```env
GROQ_API_KEY=YOUR_API_KEY
MODEL_NAME=llama-3.3-70b-versatile
```

---

# ▶ Run

```bash
streamlit run app.py
```

---

# 🧪 Example Workflow

```
Upload Transcript
        │
        ▼
Extract Text
        │
        ▼
Clean Transcript
        │
        ▼
Groq AI
        │
        ▼
Generate Summary
        │
        ▼
Entity Extraction
        │
        ▼
Sentiment Analysis
        │
        ▼
Next Best Action
        │
        ▼
Download Report
```

---

# 📈 Future Enhancements

- ✅ Retrieval-Augmented Generation (RAG)
- ✅ FAISS Vector Database
- ✅ Company Policy Search
- ✅ Dashboard Analytics
- ✅ SQLite Database
- ✅ PDF Report Generation
- ✅ Multi-user Authentication
- ✅ Voice Transcript Upload
- ✅ FastAPI Backend
- ✅ Docker Deployment
- ✅ AWS / Azure Deployment

---

# 🎯 Use Cases

- Customer Support Centers
- Banking
- Insurance
- Telecom
- Healthcare
- Retail
- E-commerce

---

# 📊 AI Capabilities

| Capability | Status |
|------------|--------|
| Call Summarization | ✅ |
| Entity Extraction | ✅ |
| Customer Intent | ✅ |
| Sentiment Analysis | ✅ |
| Key Issues | ✅ |
| Action Items | ✅ |
| Next Best Action | ✅ |
| RAG | ✅ |
| PDF Reports | ✅ |

---

# 👨‍💻 Author

**Sachin Yaganti**

B.Tech Computer Science Engineering

KL University

GitHub:
https://github.com/sachinyaganti

LinkedIn:
www.linkedin.com/in/yaganti-deepak-sachin-sai-chowdary-a374482a5


---

# 📜 License

This project is licensed under the MIT License.

---

# ⭐ Support

If you found this project useful,

⭐ Star this repository

🍴 Fork it

💡 Contribute

---

<div align="center">

Made with ❤️ using Python, Streamlit and Groq AI

</div>
