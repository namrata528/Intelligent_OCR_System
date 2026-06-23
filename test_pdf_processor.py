from modules.pdf_processor import pdf_to_text

result = pdf_to_text("sample_docs/NamrataShindeResume.pdf")

print("Pages:", result["page_count"])
print("\nText:\n")
print(result["text"])