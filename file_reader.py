from pathlib import Path
from docx import Document

def read_docx(filepath):
    """Read a .docx file and extract all text."""
    doc = Document(filepath)
    paragraphs = []
    for para in doc.paragraphs:
        if para.text.strip():
            paragraphs.append(para.text)
    return '\n'.join(paragraphs)

def read_txt(filepath):
    """Read a plain text file or markdown file."""
    return Path(filepath).read_text(encoding='utf-8')

def read_file(filepath):
    """Read a file based on its extension."""
    ext = Path(filepath).suffix.lower()
    if ext == '.docx':
        return read_docx(filepath)
    elif ext in ('.txt', '.md'):
        return read_txt(filepath)
    else:
        raise ValueError(f"Unsupported file format: {ext}")
