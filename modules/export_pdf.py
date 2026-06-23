from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer
)

from reportlab.lib.styles import getSampleStyleSheet


def create_pdf_report(
    extracted_text,
    document_type,
    extracted_json,
    output_file="report.pdf"
):

    pdf = SimpleDocTemplate(output_file)

    styles = getSampleStyleSheet()

    content = []

    content.append(
        Paragraph(
            "Intelligent OCR Report",
            styles["Title"]
        )
    )

    content.append(Spacer(1, 12))

    content.append(
        Paragraph(
            f"Document Type: {document_type}",
            styles["Normal"]
        )
    )

    content.append(Spacer(1, 12))

    content.append(
        Paragraph(
            "OCR Text",
            styles["Heading2"]
        )
    )

    content.append(
        Paragraph(
            extracted_text.replace("\n", "<br/>"),
            styles["Normal"]
        )
    )

    content.append(Spacer(1, 12))

    content.append(
        Paragraph(
            "Extracted JSON",
            styles["Heading2"]
        )
    )

    content.append(
        Paragraph(
            str(extracted_json),
            styles["Normal"]
        )
    )

    pdf.build(content)

    return output_file