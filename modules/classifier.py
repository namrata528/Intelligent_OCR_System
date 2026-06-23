import ollama


def classify_document(ocr_text):
    prompt = f"""
    Classify the following document.

    OCR Text:
    {ocr_text}

    Possible document types:
    - Invoice
    - Resume
    - Aadhaar
    - PAN
    - Receipt
    - Passport
    - Bank Statement
    - Other

    Return ONLY the document type.
    """

    response = ollama.chat(
        model="llama3",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response["message"]["content"].strip()