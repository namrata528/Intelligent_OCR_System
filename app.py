
import streamlit as st
import tempfile

from modules.classifier import classify_document
from modules.extractor import extract_information
from modules.validator import validate_data
from modules.chatbot import ask_document_question
from modules.pdf_processor import pdf_to_text
from modules.ocr_with_confidence import extract_text_with_confidence
from modules.export_csv import json_to_csv
from modules.export_pdf import create_pdf_report


# ================= PAGE CONFIG =================

st.set_page_config(
    page_title="Intelligent OCR System",
    page_icon="🤖",
    layout="wide"
)

# ================= STYLING =================

st.markdown("""
<style>

.hero {
    background: linear-gradient(135deg,#2563eb,#7c3aed);
    padding: 30px;
    border-radius: 20px;
    color: white;
    text-align: center;
}

.chat-container {
    background: white;
    padding: 20px;
    border-radius: 15px;
    box-shadow: 0px 4px 12px rgba(0,0,0,0.08);
}

.answer-box {
    background: #eef2ff;
    padding: 15px;
    border-radius: 12px;
    border-left: 5px solid #2563eb;
}

</style>
""", unsafe_allow_html=True)

# ================= HEADER =================

st.markdown("""
<div class="hero">
    <h1>🤖 Intelligent OCR System</h1>
    <h3>Open Source OCR + Llama3 Document Intelligence</h3>
    <p>
        Upload documents, extract text, classify document types,
        generate structured JSON and validate information.
    </p>
</div>
""", unsafe_allow_html=True)

st.write("")

# ================= METRICS =================

c1, c2, c3, c4 = st.columns(4)

with c1:
    st.metric("OCR Engine", "EasyOCR")

with c2:
    st.metric("LLM", "Llama3")

with c3:
    st.metric("Validation", "Active")

with c4:
    st.metric("JSON Output", "Enabled")

st.markdown("---")

# ================= FILE UPLOAD =================

st.subheader("📤 Upload Document")

uploaded_file = st.file_uploader(
    "Upload Image or PDF",
    type=["jpg", "jpeg", "png", "pdf"]
)


# ================= PROCESS =================

if uploaded_file:

    import time

    start_time = time.time()

    file_extension = uploaded_file.name.split(".")[-1].lower()

    with tempfile.NamedTemporaryFile(
        delete=False,
        suffix=f".{file_extension}"
    ) as tmp_file:

        tmp_file.write(uploaded_file.read())
        file_path = tmp_file.name

    left, right = st.columns([1, 1])

    # ================= LEFT =================

    with left:

        st.subheader("📄 Uploaded Document")

        if file_extension != "pdf":

            st.image(
                file_path,
                use_container_width=True
            )

        else:

            st.success("📚 PDF Uploaded Successfully")

    # ================= RIGHT =================

    with right:

        st.subheader("⚡ Processing Status")

        progress_bar = st.progress(0)

        status_box = st.empty()

        # ---------------- STEP 1 ----------------

        status_box.info("📂 File Uploaded Successfully")
        progress_bar.progress(10)

        # ---------------- STEP 2 ----------------

        status_box.warning(
            "🔍 Running OCR Engine..."
        )

        if file_extension == "pdf":

            pdf_result = pdf_to_text(file_path)

            if isinstance(pdf_result, dict):

                extracted_text = pdf_result["text"]
                page_count = pdf_result["page_count"]

            else:

                extracted_text = pdf_result
                page_count = 0

        else:

            ocr_result = extract_text_with_confidence(
                file_path
            )

            extracted_text = ocr_result["text"]

            confidence_data = ocr_result[
                "confidence_data"
            ]

            page_count = 1

        progress_bar.progress(40)

        status_box.success(
            "✅ OCR Extraction Completed"
        )

        # ---------------- STEP 3 ----------------

        status_box.warning(
            "🏷 Detecting Document Type..."
        )

        document_type = classify_document(
            extracted_text
        )

        progress_bar.progress(65)

        status_box.success(
            f"✅ Document Classified: {document_type}"
        )

        # ---------------- STEP 4 ----------------

        status_box.warning(
            "📦 Extracting Structured Data..."
        )

        extracted_json = extract_information(
            extracted_text
        )

        progress_bar.progress(90)

        status_box.success(
            "✅ Information Extraction Completed"
        )

        # ---------------- STEP 5 ----------------

        processing_time = round(
            time.time() - start_time,
            2
        )

        progress_bar.progress(100)

        status_box.success(
            f"🎉 Processing Completed in {processing_time} seconds"
        )

        # ---------------- SUMMARY ----------------

        st.markdown("---")

        st.subheader("📊 Processing Summary")

        col1, col2 = st.columns(2)

        with col1:

            st.metric(
                "Pages Processed",
                page_count
            )

            st.metric(
                "Document Type",
                document_type
            )

        with col2:

            st.metric(
                "OCR Engine",
                "EasyOCR"
            )

            st.metric(
                "AI Model",
                "Llama3"
            )

        st.success(
            "✅ Document Ready For Analysis"
        )


    # ================= PDF INFO =================

    if file_extension == "pdf":

        st.markdown("---")

        st.subheader("📚 PDF Information")

        st.metric(
            "Pages",
            page_count
        )

    # ================= OCR TEXT =================

    st.markdown("---")

    st.subheader("📄 Extracted OCR Text")

    st.text_area(
        "OCR Result",
        extracted_text,
        height=300
    )

    # ================= CONFIDENCE =================

    if file_extension != "pdf":

        st.markdown("---")

        st.subheader("📊 OCR Confidence Scores")

        for item in confidence_data:

            col1, col2 = st.columns([3, 2])

            with col1:
                st.write(item["text"])

            with col2:
                st.progress(
                    item["confidence"] / 100
                )

                st.write(
                    f"{item['confidence']}%"
                )

    # ================= DOCUMENT TYPE =================

    st.markdown("---")

    st.subheader("🏷 Document Classification")

    st.success(document_type)

    # ================= JSON OUTPUT =================

    st.markdown("---")

    st.subheader("📦 Structured JSON Output")

    st.json(extracted_json)

    # ================= CSV DOWNLOAD =================

    csv_file = json_to_csv(
        extracted_json,
        "output.csv"
    )

    with open(csv_file, "rb") as f:

        st.download_button(
            label="📥 Download CSV",
            data=f,
            file_name="document_data.csv",
            mime="text/csv"
        )

    # ================= VALIDATION =================

    st.markdown("---")

    st.subheader("✅ Validation Results")

    validation_result = validate_data(
        extracted_json
    )

    if validation_result:
        st.json(validation_result)
    else:
        st.info(
            "No fields available for validation."
        )

    # ================= PDF REPORT =================

    pdf_file = create_pdf_report(
        extracted_text,
        document_type,
        extracted_json
    )

    with open(pdf_file, "rb") as f:

        st.download_button(
            label="📄 Download PDF Report",
            data=f,
            file_name="ocr_report.pdf",
            mime="application/pdf"
        )

    # ================= CHATBOT =================

    st.markdown("---")

    st.markdown("""
    <div class="chat-container" style="padding: 20px; border-radius: 15px; background-color: #f9fafb;">
        <h2>🤖 AI Document Assistant</h2>
    </div>
    """, unsafe_allow_html=True)

    question = st.text_input(
        "Ask anything about the document"
    )

    if question:

        with st.spinner(
            "Analyzing document..."
        ):

            answer = ask_document_question(
                extracted_text,
                question
            )

        st.markdown(
            f"""
            <div class="answer-box">
            <b>AI Answer:</b><br><br>
            {answer}
            </div>
            """,
            unsafe_allow_html=True
        )

# ================= FOOTER =================

st.markdown("---")

st.caption(
    "Developed using EasyOCR + Ollama Llama3 + Streamlit"
)

