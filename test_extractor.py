from modules.extractor import extract_information

sample_text = """
Invoice No: INV-1001
Date: 12/06/2026
Customer: Sai Traders
Phone: 9876543210
Amount: Rs 5000
"""

result = extract_information(sample_text)

print(result)
print(type(result))