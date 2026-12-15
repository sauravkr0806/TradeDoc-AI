try:
    number = int("hello")
    print(number)

except ValueError:
    print("Invalid number! Please enter a valid integer.")

print("Program completed successfully!")

import os

pdf_file = "invoice.pdf"

try:
    if not os.path.exists(pdf_file):
        raise FileNotFoundError("Invoice PDF not found!")

    print("PDF file found successfully!")

except FileNotFoundError as error:
    print("File Error:", error)

from docling.document_converter import DocumentConverter

try:
    converter = DocumentConverter()
    result = converter.convert("invoice.pdf")

    text = result.document.export_to_markdown()

    print("\nPDF extracted successfully!")

except Exception as error:
    print("\nPDF Extraction Error:", error) 

import ollama

try:
    response = ollama.chat(
        model="qwen2.5:3b",
        messages=[
            {
                "role": "user",
                "content": "Extract invoice information."
            }
        ]
    )

    print("\nQwen connection successful!")
    print(response["message"]["content"])

except Exception as error:
    print("\nQwen Error:", error)       

import json
import ollama
from docling.document_converter import DocumentConverter

try:
    # Step 1: Read PDF
    converter = DocumentConverter()
    result = converter.convert("invoice.pdf")
    text = result.document.export_to_markdown()

    # Step 2: Send text to Qwen
    prompt = f"""
    Extract invoice_number, invoice_date,
    total_amount and currency.

    Return valid JSON only.
    If information is missing, return null.
    Do not guess.

    Invoice Text:
    {text}
    """

    response = ollama.chat(
        model="qwen2.5:3b",
        messages=[{"role": "user", "content": prompt}],
        format="json"
    )

    # Step 3: Convert response into dictionary
    invoice_data = json.loads(response["message"]["content"])

    print("\nInvoice extracted successfully!")
    print(invoice_data)

except FileNotFoundError:
    print("Error: Invoice PDF not found!")

except json.JSONDecodeError:
    print("Error: Qwen returned invalid JSON!")

except Exception as error:
    print("Pipeline Error:", error)


