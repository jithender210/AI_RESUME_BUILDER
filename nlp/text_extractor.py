import os

import pdfplumber

from docx import Document


# --------------------------------------------------
# Extract PDF Text
# --------------------------------------------------

def extract_pdf_text(file_path):

    text = ""

    with pdfplumber.open(file_path) as pdf:

        for page in pdf.pages:

            page_text = page.extract_text()

            if page_text:

                text += page_text + "\n"


    return text


# --------------------------------------------------
# Extract DOCX Text
# --------------------------------------------------

def extract_docx_text(file_path):

    document = Document(file_path)

    text = ""

    # Extract paragraphs
    for paragraph in document.paragraphs:

        if paragraph.text.strip():

            text += paragraph.text + "\n"


    # Extract tables
    for table in document.tables:

        for row in table.rows:

            for cell in row.cells:

                if cell.text.strip():

                    text += cell.text + "\n"


    return text


# --------------------------------------------------
# Main Text Extraction Function
# --------------------------------------------------

def extract_text(file_path):

    extension = os.path.splitext(
        file_path
    )[1].lower()


    # PDF
    if extension == ".pdf":

        return extract_pdf_text(
            file_path
        )


    # DOCX
    elif extension == ".docx":

        return extract_docx_text(
            file_path
        )


    # DOC
    elif extension == ".doc":

        raise ValueError(
            "Old .doc files are not supported directly. "
            "Please convert the file to .docx or PDF."
        )


    else:

        raise ValueError(
            "Unsupported file format."
        )