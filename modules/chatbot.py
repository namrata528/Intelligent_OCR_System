import ollama


def ask_document_question(document_text, question):

    prompt = f"""
    You are a document assistant.

    Document Content:
    {document_text}

    User Question:
    {question}

    Answer only from the document.
    If information is not present, say:
    "Information not found in document."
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

    return response["message"]["content"]