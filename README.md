# Personal Finance Chatbot

**Intelligent Guidance for Savings, Taxes, and Investments**  
Built with **Python**, **Streamlit**, **IBM Granite (watsonx)**, and **Hugging Face**.

---

## Overview
This Personal Finance Chatbot provides:

- Personalized guidance on **savings, taxes, and beginner-friendly investments**
- Rule-based calculators for **Income Tax**, **SIP growth**, and **Emergency Fund**
- Transparent, cite-backed answers using a **Retrieval-Augmented Generation (RAG)** pipeline
- Exportable summaries and step-by-step action plans

The system combines a lightweight **Streamlit UI**, a **FAISS vector index** for knowledge retrieval, and **IBM Granite LLM** for explanation generation.

---

## Features

- **Ask Questions:** Example – “I earn ₹9 LPA in Bengaluru. How much tax under the new regime?”
- **Goal Planning:** Emergency fund, debt payoff, or retirement planning
- **Explain Like I’m 15:** Simplified explanations
- **Export Plans:** PDF or Markdown export of advice and calculations
- **Jurisdiction Support:** Currently India (FY 2025-26), with plans for multi-country support

---

## Tech Stack

- **Python 3.10+**
- **Streamlit** – UI and chat interface
- **FAISS** – Vector database for semantic search
- **Hugging Face** – Sentence transformers for embedding
- **IBM Granite (watsonx)** – LLM for answer generation
- **Calculators:** Python functions for tax, SIP, and emergency funds

---

## Folder Structure

