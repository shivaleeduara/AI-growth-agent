# AI Growth Agent

An autonomous multi-agent AI system that automates sponsorship outreach by researching companies, generating personalized emails, managing a Google Sheets CRM, and tracking outreach.

## Features

- Automated lead discovery from CSV
- AI-powered company research (Groq Llama 3)
- Lead scoring
- Personalized email generation
- Google Sheets CRM integration
- Gmail API automation
- Follow-up tracking

## Tech Stack

- Python
- Groq API
- Gmail API
- Google Sheets API
- Pandas
- GSpread

## Project Structure

```
AI-growth-agent/
├── agents/
├── credentials/
├── data/
├── logs/
├── templates/
├── main.py
├── requirements.txt
└── README.md
```

## Run

```bash
python -m venv venv
venv\Scripts\activate
python -m pip install -r requirements.txt
python main.py
```

## Results

- Automated sponsorship outreach workflow
- Centralized CRM with follow-up tracking
- Personalized email generation
- Research pipeline capable of processing 100+ prospects