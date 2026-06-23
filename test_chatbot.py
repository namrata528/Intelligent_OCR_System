from modules.chatbot import ask_document_question

document_text = """
Invoice No: INV-1001
Date: 12/06/2026
Customer: Sai Traders
Amount: Rs 5000
"""

question = "What is the invoice number?"

answer = ask_document_question(
    document_text,
    question
)

print(answer)