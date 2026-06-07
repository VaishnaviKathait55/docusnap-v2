def load_text(text):
    if not text or not text.strip():
        raise ValueError("Input text is empty")
    
    return text.strip()
