from fastapi import FastAPI, File, UploadFile
from fastapi.middleware.cors import CORSMiddleware
import json
from pdf_processor import pdf_to_images
from image_preprocess import preprocess
from ocr_engine import run_ocr
from layout_parser import group_rows
import numpy as np

app = FastAPI()

# Enable CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/ocr")
async def ocr_endpoint(file: UploadFile = File(...)):
    if not file.filename.lower().endswith(".pdf"):
        return {"error": "Only PDF files are supported"}

    # Read PDF file bytes
    pdf_bytes = await file.read()

    # ✅ Pass bytes directly to pdf_to_images
    pages = pdf_to_images(pdf_bytes)  

    pages_data = []

    for i, pil_img in enumerate(pages):
        processed = preprocess(pil_img)
        blocks = run_ocr(processed)
        rows = group_rows(blocks)

        # Sort blocks in each row by X-coordinate
        page_text_lines = []
        for row in rows:
            sorted_row = sorted(row, key=lambda b: b["x"])
            line_text = " ".join([b["text"] for b in sorted_row])
            page_text_lines.append(line_text)

        page_text = "\n".join(page_text_lines)

        pages_data.append({
            "page": i + 1,
            "text": page_text
        })

    return {"pages": pages_data}