import fitz

def load_pdf(path):
    doc = fitz.open(path)

    all_text = []

    for page in doc:
        text = page.get_text()
        all_text.append(text)

    doc.close()
    return "\n".join(all_text)