from docling.document_converter import DocumentConverter

converter = DocumentConverter()

result = converter.convert("invoice.pdf")

text = result.document.export_to_markdown()

print(text)

# print("Step 1: Starting Docling")

# from docling.document_converter import DocumentConverter

# print("Step 2: Docling imported")

# converter = DocumentConverter()

# print("Step 3: Converter created")

# result = converter.convert("invoice.pdf")

# print("Step 4: PDF converted")

# text = result.document.export_to_markdown()

# print("Step 5: Text extracted")

# print(text)

# print("\n--- Extracted Invoice Text ---")
# print(text[:500])

# if "INV" in text:
#     print("Invoice number pattern found")
# else:
#     print("Invoice number pattern not found")

for word in text.split():
    if word.startswith("INV") and word[3:].isdigit():
        print("Actual Invoice Number:", word)    


for word in text.split():
    if "-" in word and len(word) == 10:
        print("Possible Invoice Date:", word)

for word in text.split():
    if word.isdigit() and len(word) >= 4:
        print("Possible Amount:", word)

# for line in text.splitlines():
#     if "Grand Total" in line:
#         print("Grand Total Found:", line)

for line in text.splitlines():
    if "Grand Total" in line:
        numbers = line.replace(",", "").split()

        for word in numbers:
            if word.isdigit():
                print("Actual Total Amount:", word)

invoice_data = {
    "invoice_number": "INV101",
    "date": "20-11-2026",
    "total_amount": 5000,
    "currency": "INR"
}

print("\nExtracted Invoice Data:")
print(invoice_data)

import json

with open("extracted_invoice.json", "w") as file:
    json.dump(invoice_data, file, indent=4)

print("Invoice data saved successfully!")


