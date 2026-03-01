from pdf2image import convert_from_bytes
from config import DPI, POPPLER_PATH

def pdf_to_images(pdf_bytes):
    pages = convert_from_bytes(pdf_bytes, dpi=DPI, poppler_path=POPPLER_PATH)
    return pages