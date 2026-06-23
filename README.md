# Intelligent OCR System

## Overview

Intelligent OCR System is an AI-powered document processing application built using Python, Streamlit, EasyOCR, PyTorch, and Llama3 (Ollama).

The system can:

* Extract text from images
* Extract text from PDF documents
* Classify document types
* Extract structured information in JSON format
* Validate extracted data
* Answer questions about uploaded documents using AI
* Generate confidence scores for OCR results
* Export extracted data to CSV
* Generate downloadable PDF reports

---

# Features

## OCR Text Extraction

* Extract text from JPG, JPEG, PNG images
* EasyOCR-based text recognition

## PDF Processing

* Extract text from multi-page PDFs
* Uses PyMuPDF (fitz)

## Document Classification

* Resume
* Invoice
* Aadhaar
* PAN
* Other document types

## Information Extraction

Extracts:

* Name
* Phone Number
* Email
* Address
* Education
* Skills
* Experience
* Invoice Number
* Amount

## Validation

Validates:

* Phone Number
* Email Address
* Aadhaar Number
* PAN Number
* GST Number

## AI Document Assistant

Ask questions such as:

* What is the candidate name?
* What is the email address?
* What skills are mentioned?
* What is the invoice amount?

## OCR Confidence Scores

Displays confidence percentage for detected text.

## Export Features

* CSV Download
* PDF Report Download

---

# Technology Stack

## Frontend

* Streamlit

## OCR Engine

* EasyOCR

## Deep Learning Framework

* PyTorch

## Large Language Model

* Llama3 (Ollama)

## PDF Processing

* PyMuPDF

## Data Processing

* Pandas

## Report Generation

* ReportLab

---



# Installation

## Step 1: Clone Project

```bash
git clone <repository-url>
cd IntelligentOCR
```

---

## Step 2: Create Virtual Environment

### Windows

```bash
python -m venv venv
```

Activate:

```bash
venv\Scripts\activate
```

---

## Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

Or install manually:

```bash
pip install streamlit
pip install easyocr
pip install torch
pip install torchvision
pip install ollama
pip install pymupdf
pip install pandas
pip install reportlab
pip install opencv-python
pip install numpy
```

---

# Install Ollama

Download:

https://ollama.com/download

Verify installation:

```bash
ollama --version
```

---

# Download Llama3 Model

```bash
ollama pull llama3
```

Verify:

```bash
ollama list
```

Expected:

```text
llama3
```

---

# Running the Application

Activate virtual environment:

```bash
venv\Scripts\activate
```

Start Streamlit:

```bash
streamlit run app.py
```

Application URL:

```text
http://localhost:8501
```

---

# Supported File Types

Images:

```text
.jpg
.jpeg
.png
```

PDF:

```text
.pdf
```

---

# Sample Workflow

1. Upload image or PDF.
2. OCR extracts text.
3. AI classifies document type.
4. Information is extracted as JSON.
5. Validation checks are performed.
6. Confidence scores are displayed.
7. User can ask questions about the document.
8. Download CSV or PDF report.

---

# Example Commands

Run OCR Test:

```bash
python test_ocr.py
```

Run Classifier Test:

```bash
python test_classifier.py
```

Run Extractor Test:

```bash
python test_extractor.py
```

Run Validator Test:

```bash
python test_validator.py
```

Run Chatbot Test:

```bash
python test_chatbot.py
```

Run Confidence Test:

```bash
python test_confidence.py
```

---

# Future Enhancements

* Scanned PDF OCR
* Multi-language OCR
* Database Integration
* User Authentication
* Document History
* Cloud Deployment

---

# Author
Namrata Shinde

B.Tech Computer Science & Engineering

Intelligent OCR System Project
