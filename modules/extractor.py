
import ollama
import json
import re


def extract_information(ocr_text):

    prompt = f"""
You are an information extraction system.

Extract important information from the document text below.

Document Text:
{ocr_text}

Return ONLY a valid JSON object.

Rules:
- Do not explain anything.
- Do not use markdown.
- Do not use ```json.
- Do not use \\n in values.
- Missing values should be empty strings.
- Output must be valid JSON.

Format:

{{
    "document_type":"",
    "name":"",
    "phone":"",
    "email":"",
    "address":"",
    "education":"",
    "skills":"",
    "experience":"",
    "invoice_number":"",
    "amount":""
}}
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

    raw_output = response["message"]["content"]

    raw_output = raw_output.replace("```json", "")
    raw_output = raw_output.replace("```", "")

    match = re.search(
        r"\{.*\}",
        raw_output,
        re.DOTALL
    )

    if match:

        json_text = match.group()

        json_text = json_text.replace("\\n", " ")
        json_text = json_text.replace("\\t", " ")

        try:

            return json.loads(json_text)

        except Exception as e:

            return {
                "error": str(e),
                "raw_output": json_text
            }

    return {
        "error": "No JSON found",
        "raw_output": raw_output
    }
