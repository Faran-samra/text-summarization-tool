import os
import pdfplumber
import pytesseract
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"
from PIL import Image
from docx import Document
from transformers import pipeline
import streamlit as st

# ==============================
# 🧠 AI TEXT SUMMARIZATION TOOL
# ==============================

os.environ["TRANSFORMERS_NO_TF_WARNING"] = "1"
os.environ["TRANSFORMERS_BACKEND"] = "pt"

@st.cache_resource
def load_model():
    summarizer = pipeline(
        "summarization",
        model="sshleifer/distilbart-cnn-12-6",
        framework="pt"
    )
    return summarizer

summarizer = load_model()

def extract_text_from_file(uploaded_file):
    file_type = uploaded_file.type

    if "pdf" in file_type:
        with pdfplumber.open(uploaded_file) as pdf:
            pages = [page.extract_text() for page in pdf.pages if page.extract_text()]
            text = "\n".join(pages)
        return text

    elif "word" in file_type or uploaded_file.name.endswith(".docx"):
        doc = Document(uploaded_file)
        text = "\n".join([p.text for p in doc.paragraphs])
        return text

    elif "image" in file_type:
        image = Image.open(uploaded_file)
        text = pytesseract.image_to_string(image)
        return text

    else:
        return ""

def summarize_text(text, max_length=130, min_length=30):
    max_chunk_words = 400
    words = text.split()
    chunks = [" ".join(words[i:i + max_chunk_words]) for i in range(0, len(words), max_chunk_words)]
    summaries = []

    for chunk in chunks:
        try:
            summary = summarizer(
                chunk,
                max_length=max_length,
                min_length=min_length,
                truncation=True,
                do_sample=False
            )[0]['summary_text']
            summaries.append(summary)
        except Exception as e:
            summaries.append(f"[⚠️ Error summarizing section: {e}]")

    if len(summaries) > 1:
        combined = " ".join(summaries)
        final_summary = summarizer(
            combined,
            max_length=max_length,
            min_length=min_length,
            truncation=True
        )[0]['summary_text']
        return final_summary

    return summaries[0] if summaries else "⚠️ No summary generated."

# ==========================
# 🌐 STREAMLIT INTERFACE
# ==========================
st.set_page_config(page_title="AI Text Summarizer", page_icon="🧠", layout="centered")

st.title("🧠 AI-Powered Text Summarization Tool")
st.write("Upload a document (PDF, Word, or Image) or paste text to get an instant AI-generated summary.")

option = st.radio("Select Input Type:", ["📝 Paste Text", "📄 Upload File"])
input_text = ""
uploaded_file = None

if option == "📝 Paste Text":
    input_text = st.text_area("Enter your text below:", height=250)

elif option == "📄 Upload File":
    uploaded_file = st.file_uploader("Upload PDF, DOCX, or Image file:", type=["pdf", "docx", "png", "jpg", "jpeg"])
    if uploaded_file is not None:
        with st.spinner("📚 Extracting text from file..."):
            extracted_text = extract_text_from_file(uploaded_file)
            if extracted_text.strip():
                st.success("✅ Text extracted successfully!")
                input_text = extracted_text
                with st.expander("📜 View Extracted Text"):
                    st.write(extracted_text)
            else:
                st.error("⚠️ Could not extract text from this file. Please try another.")

st.sidebar.header("⚙️ Summary Settings")
min_len = st.sidebar.slider("Minimum Summary Length", 20, 200, 40)
max_len = st.sidebar.slider("Maximum Summary Length", 50, 500, 150)

if st.button("✨ Generate Summary"):
    if input_text.strip() == "":
        st.warning("⚠️ Please enter or upload text to summarize!")
    else:
        with st.spinner("🧠 Summarizing your text..."):
            summary = summarize_text(input_text, max_length=max_len, min_length=min_len)
            st.success("✅ Summary generated successfully!")
            st.subheader("📋 Summary:")
            st.write(summary)

            summary_bytes = summary.encode("utf-8")
            st.download_button("💾 Download Summary", summary_bytes, "summary.txt", "text/plain")

st.markdown("---")
st.caption("Developed by Muhammad Faran 🚀 | Powered by Hugging Face Transformers & Streamlit")
