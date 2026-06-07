# This is the file that makes the loaders folder feel like a clean API. 

# the dot mean "from the current package". This is called a relative import.
from .pdf_loader import load_pdf
from .url_loader import load_url
from .text_loader import load_text

def load(input_string):      # -> a router function 
    if input_string.startswith("http://") or input_string.startswith("https://"):
        return load_url(input_string)
    
    elif input_string.endswith(".pdf"):
        return load_pdf(input_string)
    
    else:
        return load_text(input_string)