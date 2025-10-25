🧠 AI Text Summarization Tool

A powerful NLP-based Text Summarization Tool built with Streamlit and Hugging Face Transformers.
It automatically summarizes large text documents, PDFs, Word files, or even scanned images using OCR (Tesseract).

🚀 Features

✅ Text Input Options

Paste plain text directly

Upload PDF, Word (.docx), or Image files (.jpg, .png, .jpeg)

✅ Automatic Text Extraction

Extracts text from documents using pdfplumber and python-docx

Extracts text from images using pytesseract (OCR)

✅ AI-Powered Summarization

Uses the lightweight and high-quality model DistilBART (CNN-12-6) from Hugging Face

Adjustable summary length controls

✅ Modern Streamlit UI

Clean, responsive web interface

Download summarized text as a .txt file

🧩 Tech Stack
Component	Technology
Frontend/UI	Streamlit
NLP Model	Hugging Face Transformers (DistilBART)
Backend	Python
OCR Engine	Tesseract
File Handling	pdfplumber, python-docx, Pillow
⚙️ Installation
1. Clone this repository
git clone https://github.com/<your-username>/text-summarization-tool.git
cd text-summarization-tool

2. Install dependencies
pip install -r requirements.txt

3. (Optional) Install Tesseract OCR

If you want image text extraction (OCR):

Windows: Download Tesseract

Then set the path in your code (if needed):

pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

▶️ Run the App Locally
streamlit run app.py


Then open your browser at 👉 http://localhost:8501

☁️ Deployment

You can easily deploy this app on:

Streamlit Cloud → https://share.streamlit.io

Render.com or Hugging Face Spaces
	
🧾 License

This project is open-source under the MIT License.

👨‍💻 Author

Muhammad Faran
