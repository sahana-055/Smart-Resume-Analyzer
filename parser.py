import io
import os
from typing import Union

try:
    import PyPDF2
except Exception:
    PyPDF2 = None

try:
    import docx
except Exception:
    docx = None


def extract_text_from_file(uploaded_file) -> str:
    """Accepts a Streamlit UploadedFile or a file path, returns extracted text.
    Minimal support: txt, pdf, docx."""
    name = getattr(uploaded_file, 'name', None) or str(uploaded_file)
    ext = os.path.splitext(name)[1].lower()
    data = uploaded_file.read() if hasattr(uploaded_file, 'read') else None

    if ext == '.txt':
        if data is not None:
            try:
                return data.decode('utf-8', errors='ignore')
            except Exception:
                return str(data)
        with open(name, 'r', encoding='utf-8', errors='ignore') as f:
            return f.read()

    if ext == '.pdf':
        if PyPDF2 is None:
            raise RuntimeError('PyPDF2 is required to parse PDFs. Add it to requirements.')
        reader = PyPDF2.PdfReader(io.BytesIO(data))
        texts = []
        for page in reader.pages:
            try:
                texts.append(page.extract_text() or '')
            except Exception:
                pass
        return '\n'.join(texts)

    if ext == '.docx':
        if docx is None:
            raise RuntimeError('python-docx is required to parse DOCX. Add it to requirements.')
        if data is not None:
            bio = io.BytesIO(data)
            doc = docx.Document(bio)
        else:
            doc = docx.Document(name)
        paragraphs = [p.text for p in doc.paragraphs]
        return '\n'.join(paragraphs)

    raise ValueError('Unsupported file type for extraction: ' + ext)
