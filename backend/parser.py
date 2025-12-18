import re
import pdfplumber

def extract_text_from_pdf(path):
    """
    Extracts clean text from your question bank PDF.
    """
    final_text = ""

    with pdfplumber.open(path) as pdf:
        for page in pdf.pages:
            txt = page.extract_text() or ""
            final_text += txt + "\n"

    # Cleanup
    final_text = re.sub(r'[ \t]+', ' ', final_text)      # remove double spaces
    final_text = re.sub(r'\n{2,}', '\n', final_text)     # remove extra newlines

    return final_text.strip()
