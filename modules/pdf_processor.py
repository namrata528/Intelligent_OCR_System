import fitz 


def pdf_to_text(pdf_path):

    text = ""
    page_count = 0

    try:

        doc = fitz.open(pdf_path)

        page_count = len(doc)

        for page in doc:
            text += page.get_text() + "\n"

        doc.close()

        return {
            "page_count": page_count,
            "text": text
        }

    except Exception as e:

        return {
            "page_count": 0,
            "text": f"PDF Error: {str(e)}"
        }