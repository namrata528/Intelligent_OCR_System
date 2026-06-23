from modules.ocr_with_confidence import extract_text_with_confidence

result = extract_text_with_confidence(
    "sample_docs/test.jpg"
)

print("\nOCR TEXT:\n")
print(result["text"])

print("\nCONFIDENCE SCORES:\n")

for item in result["confidence_data"]:
    print(
        item["text"],
        "->",
        item["confidence"],
        "%"
    )