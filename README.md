# CrPC Schedule II & III — Section Lookup with AI

A fast, searchable web application built with **Python** and **Streamlit** that lets users look up Pakistan Penal Code (PPC) section details under **Schedule II** and **Schedule III** of the Code of Criminal Procedure (CrPC). It also includes an optional **Groq AI** assistant to explain sections in plain English and answer follow-up questions.

## Features

- **Instant Section Search (Schedule II):** Enter any PPC section number (e.g., `109`, `110`, `302`) to view the offence, arrest powers, warrant/summons status, bailability, compoundability, punishment, and trial court.
- **Linked Sub-Clauses & Chapters:** Continuation rows and chapter headers are pre-cleaned and mapped to their parent sections.
- **Schedule III Tab:** Quick reference table for the ordinary powers of Provincial Magistrates.
- **Pure Python Dataset:** All cleaned data is stored in `crpc_data.py`—no external Excel files or `openpyxl` required at runtime.
- **Free AI Explanations (Groq API):**
  - One-click *"Explain in Simple Words"* button.
  - Free-form Q&A box for specific questions about the selected section.
  - Sidebar switcher for Groq free-tier models (`openai/gpt-oss-120b`, `openai/gpt-oss-20b`, `qwen/qwen3.8-27b`).

## Project Structure

```text
├── app.py              # Main Streamlit web application
├── crpc_data.py        # Complete cleaned Schedule II & III data in Python
├── requirements.txt    # Python dependencies
└── README.md           # Project documentation
