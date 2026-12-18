from pathlib import Path
from pypdf import PdfReader, PdfWriter
import tempfile
import os

def reader(path):
    r = PdfReader(path)
    if r.is_encrypted:
        raise ValueError('Encrypted PDFs are not supported')
    return r

def page_count(path):
    return len(reader(path).pages)

def merge(paths, output):
    paths = [Path(p).resolve() for p in paths]
    output = Path(output).resolve()
    if not paths or output.suffix.lower() != '.pdf' or output in paths:
        raise ValueError('Select input PDFs and a separate PDF output')
    if output.exists():
        raise FileExistsError('Output already exists')
    writer = PdfWriter()
    for p in paths:
        writer.append(reader(p))
    temp = None
    try:
        with tempfile.NamedTemporaryFile(dir=output.parent, delete=False) as f:
            temp = Path(f.name)
            writer.write(f)
        with output.open('xb') as dest:
            try:
                with temp.open('rb') as src:
                    import shutil
                    shutil.copyfileobj(src, dest)
            except Exception:
                dest.close(); output.unlink(); raise
    finally:
        if temp: temp.unlink(missing_ok=True)
        writer.close()
    return page_count(output)
