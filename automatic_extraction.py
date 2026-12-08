from invoice_model import Invoice
from docling.document_converter import DocumentConverter

# Step 1: Read PDF
converter = DocumentConverter()
result = converter.convert("invoice.pdf")

# Step 2: Extract text
text = result.document.export_to_markdown()

print("PDF text extracted successfully!")

import re

# Extract invoice number
match = re.search(r'INV\d+', text)

if match:
    invoice_number = match.group()
    print("Invoice Number:", invoice_number)
else:
    invoice_number = None
    print("Invoice Number not found")

# Extract invoice date
date_match = re.search(r'\d{2}-\d{2}-\d{4}', text)

if date_match:
    invoice_date = date_match.group()
    print("Invoice Date:", invoice_date)
else:
    invoice_date = None
    print("Invoice Date not found")

# Extract total amount
amount_match = re.search(r'Grand Total\s*\|\s*([\d,]+)', text)

if amount_match:
    total_amount = int(amount_match.group(1).replace(",", ""))
    print("Total Amount:", total_amount)
else:
    total_amount = None
    print("Total Amount not found")

# Create invoice dictionary
invoice_data = {
    "invoice_number": invoice_number,
    "date": invoice_date,
    "total_amount": total_amount,
    "currency": "INR"
}

print("\nExtracted Invoice Data:")
print(invoice_data)

import json

with open("automatic_invoice.json", "w") as file:
    json.dump(invoice_data, file, indent=4)

print("Invoice JSON saved successfully!")

import ollama
text = result.document.export_to_markdown()

# Send invoice text to Qwen
prompt = f"""
You are an invoice extraction assistant.

Extract these fields:
- invoice_number
- invoice_date
- total_amount
- currency

Return valid JSON only.
If a field is missing, return null.
Do not guess.

Invoice Text:
{text}
"""

response = ollama.chat(
    model="qwen2.5:3b",
    messages=[
        {
            "role": "user",
            "content": prompt
        }
    ],
    format="json"
)

print("\nQwen Extracted Data:")
print(response["message"]["content"])

# Convert Qwen JSON string into Python dictionary
qwen_data = json.loads(response["message"]["content"])

# Convert total amount into integer
if qwen_data["total_amount"] is not None:
    qwen_data["total_amount"] = int(qwen_data["total_amount"])

print("\nFinal Qwen Invoice Data:")
print(qwen_data)

with open("qwen_invoice.json", "w") as file:
    json.dump(qwen_data, file, indent=4)

# Pydantic Validation
validated_invoice = Invoice(**qwen_data)

print("\nPydantic Validated Invoice:")
print(validated_invoice)    

print("\nQwen invoice JSON saved successfully!")

# Save Pydantic validated data
with open("validated_invoice.json", "w") as file:
    json.dump(validated_invoice.model_dump(), file, indent=4)

print("\nValidated invoice JSON saved successfully!")
