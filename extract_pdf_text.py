import fitz


def extract_pdf_text(pdf_path: str) -> str:
    """
    Extract text from a digital PDF using PyMuPDF.
    """
    with fitz.open(pdf_path) as pdf:
        text = ""

        for page in pdf:
            text += page.get_text()

    return text
