import json
import ollama
from io import BytesIO
from fastapi import FastAPI, UploadFile, File, HTTPException
from docling.document_converter import DocumentConverter, DocumentStream
from docling.exceptions import ConversionError
from invoice_model import Invoice
from pydantic import ValidationError

app = FastAPI()


@app.get("/")
def home():
    return {"message": "TradeDoc AI API is running successfully"}


@app.post("/documents/upload")
def upload_document(file: UploadFile = File(...)):

    if file.content_type != "application/pdf":
        raise HTTPException(
            status_code=400,
            detail="Please upload a PDF"
        )

    source = DocumentStream(
        name="invoice.pdf",
        stream=BytesIO(file.file.read())
    )

    converter = DocumentConverter()

    try:
        result = converter.convert(source)

    except ConversionError:
        raise HTTPException(
            status_code=400,
            detail="Invalid or damaged PDF file."
        )

    return {
        "filename": file.filename,
        "extracted_text": result.document.export_to_markdown()
    }


@app.post("/documents/extract")
def extract_invoice(file: UploadFile = File(...)):

    if file.content_type != "application/pdf":
        raise HTTPException(
            status_code=400,
            detail="Please upload a PDF"
        )

    source = DocumentStream(
        name="invoice.pdf",
        stream=BytesIO(file.file.read())
    )

    converter = DocumentConverter()

    try:
        result = converter.convert(source)

    except ConversionError:
        raise HTTPException(
            status_code=400,
            detail="Invalid or damaged PDF file."
        )

    text = result.document.export_to_markdown()

    if not text.strip():
        raise HTTPException(
            status_code=400,
            detail="PDF contains no readable text."
        )

    prompt = f"""
    Extract these fields from the invoice:
    - invoice_number
    - invoice_date
    - total_amount
    - currency

    Return JSON only.
    Do not guess missing information.

    Invoice Text:
    {text}
    """

    try:
        response = ollama.chat(
            model="qwen2.5:3b",
            messages=[{"role": "user", "content": prompt}],
            format="json"
        )

    except Exception:
        raise HTTPException(
            status_code=503,
            detail="Ollama service unavailable. Please check Ollama."
        )

    try:
        qwen_data = json.loads(
            response["message"]["content"]
        )

    except json.JSONDecodeError:
        raise HTTPException(
            status_code=500,
            detail="Invalid JSON response from Qwen"
        )

    try:
        validated = Invoice(**qwen_data)

    except ValidationError:
        raise HTTPException(
            status_code=422,
            detail="Missing or invalid invoice information"
        )

    return validated.model_dump()