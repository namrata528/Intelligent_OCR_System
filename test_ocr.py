from modules.ocr import extract_text

image_path = "sample_docs/test.jpg"

text = extract_text(image_path)

print("\n===== OCR RESULT =====\n")
print(text)