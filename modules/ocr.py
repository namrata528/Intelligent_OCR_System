import easyocr


def extract_text(image_path):
    reader = easyocr.Reader(['en'])

    results = reader.readtext(image_path, detail=0)

    text = "\n".join(results)

    return text