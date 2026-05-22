from pypdf import PdfReader


def extract_pdf_text(file):

    pdf = PdfReader(file.file)

    full_text = ""

    for page in pdf.pages:

        text = page.extract_text()

        if text:

            full_text += text

    return full_text