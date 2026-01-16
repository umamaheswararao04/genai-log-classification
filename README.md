# 🔍 GenAI Log Classification System

An end-to-end **GenAI-powered log classification system** that automatically categorizes system logs using a **hybrid intelligence pipeline** combining **Regex**, **BERT (NLP)**, and an **LLM-based fallback**.

This project is designed to handle real-world log data efficiently by balancing **speed, accuracy, and intelligence**, similar to how logs are processed in production systems.

---

## 🚀 Project Overview

Modern applications generate huge volumes of logs. Manually analyzing them is slow and error-prone.

This project classifies logs into categories such as:
- **INFO**
- **WARNING**
- **ERROR**
- **SECURITY**

using a **multi-stage GenAI approach**:
1. Fast rule-based detection (Regex)
2. Context-aware NLP classification (BERT)
3. Intelligent fallback reasoning (LLM)

---

## 🧠 System Architecture

Log Message
↓
Regex-based Classifier
↓ (if UNKNOWN)
BERT Embedding + ML Classifier
↓ (if low confidence)
LLM-based Fallback (GenAI)
↓
Final Log Category


---

## ✨ Key Features

- ⚡ **Fast classification** using Regex for known patterns
- 🧠 **Contextual understanding** using BERT embeddings
- 🤖 **GenAI fallback** for unseen or ambiguous logs
- 📊 Trained on real-style synthetic log data
- 🧩 Modular and extensible design
- 🌐 API-ready architecture (FastAPI supported)

---

## 🛠️ Tech Stack

- **Python**
- **Regex**
- **SentenceTransformers (BERT – MiniLM)**
- **Scikit-learn**
- **Joblib**
- **FastAPI** (optional deployment)

---

## 📁 Project Structure

CLASSIFY_LOG/
│
├── __pycache__/     
├── .idea/              
├── .venv/           
│
├── training_dataset/
│   └── synthetic_logs.csv   
│
├── training.ipynb      
├── train_bert.py      
│
├── processor_regex.py  
├── processor_bert.py   
├── processor_llm.py    
│
├── classify.py        
├── main.py            
│
├── README.md            

## 2️⃣ Run Log Classification Demo
python classify.py

## 📌 Sample Output
LOG MESSAGE:
Multiple login failures occurred on user account

CLASSIFIED USING: BERT
CONFIDENCE: 0.91
FINAL LABEL: SECURITY