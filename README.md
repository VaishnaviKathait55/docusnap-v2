# DocuSnap V2

AI-powered document summarizer supporting PDF, URL, and raw text input.
Built with LangChain + Groq (Llama 3.3 70B) using a map-reduce pipeline.

## Features
- PDF summarisation via PyMuPDF
- Web article summarisation via BeautifulSoup
- Raw text summarisation
- Custom prompt templates for map and combine phases
- Configurable chunk size and overlap
- CLI interface with argparse

## Setup

1. Clone the repo
2. Create a virtual environment — `python -m venv venv`
3. Activate it — `venv\Scripts\activate` (Windows) or `source venv/bin/activate` (Mac/Linux)
4. Install dependencies — `pip install -r requirements.txt`
5. Create `.env` file with your Groq API key — `GROQ_API_KEY=gsk_...`

## Usage

```bash
# Summarise a PDF
python main.py --input "document.pdf"

# Summarise a URL
python main.py --input "https://en.wikipedia.org/wiki/Machine_learning"

# Summarise raw text
python main.py --input "Your text here..."

# Override chunk size
python main.py --input "document.pdf" --chunk-size 1000
```

## Architecture

```
    Input (PDF / URL / Text)
            ↓
load()  — loaders/init.py routes to correct loader
            ↓
RecursiveCharacterTextSplitter — splits into chunks
            ↓
Map phase — summarises each chunk with map_prompt
            ↓
Reduce phase — combines summaries with combine_prompt
            ↓
        Final summary
```

## Tech Stack
- LangChain + LCEL
- Groq API (llama-3.3-70b-versatile)
- PyMuPDF
- BeautifulSoup4

