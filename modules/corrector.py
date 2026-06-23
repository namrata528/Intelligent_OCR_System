import ollama


def correct_ocr_text(ocr_text):

    prompt = f"""
    Correct OCR spelling mistakes.

    OCR Text:
    {ocr_text}

    Return only corrected text.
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
