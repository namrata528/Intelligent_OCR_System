import easyocr


def extract_text_with_confidence(image_path):

    reader = easyocr.Reader(['en'])

    results = reader.readtext(image_path)

    extracted_text = ""
    confidence_data = []

    for detection in results:

        bbox, text, confidence = detection

        extracted_text += text + "\n"

        confidence_data.append({
            "text": text,
            "confidence": round(confidence * 100, 2)
        })

    return {
        "text": extracted_text.strip(),
        "confidence_data": confidence_data
    }