from modules.classifier import classify_document

sample_text = """
Invoice No: INV-1001
Date: 12/06/2026
Amount: Rs 5000
Customer: Sai Traders
"""

result = classify_document(sample_text)

print("\nDocument Type:")
print(result)