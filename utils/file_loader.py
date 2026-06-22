try:
    from pypdf import PdfReader
except ImportError:
    PdfReader = None

try:
    from docx import Document
except ImportError:
    Document = None


def read_txt(uploaded_file):
    return uploaded_file.read().decode("utf-8")


def read_pdf(uploaded_file):
    if PdfReader is None:
        raise ImportError("pypdf is not installed.")

    reader = PdfReader(uploaded_file)
    text = ""

    for page in reader.pages:
        page_text = page.extract_text()
        if page_text:
            text += page_text + "\n"

    return text


def read_docx(uploaded_file):
    if Document is None:
        raise ImportError("python-docx is not installed.")

    document = Document(uploaded_file)
    text = ""

    for para in document.paragraphs:
        text += para.text + "\n"

    return text


def extract_text(uploaded_file):
    filename = uploaded_file.name.lower()

    if filename.endswith(".txt"):
        return read_txt(uploaded_file)

    elif filename.endswith(".pdf"):
        return read_pdf(uploaded_file)

    elif filename.endswith(".docx"):
        return read_docx(uploaded_file)

    return ""