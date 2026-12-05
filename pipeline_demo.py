
# Day 20 - Invoice Processing Pipeline

invoice = {
    "invoice_number": "INV101",
    "date": "20-11-2026",
    "amount": -5000,
    "currency": "INR"
}

# Step 1: Check invoice number
if invoice.get("invoice_number"):
    print("Invoice number available")
else:
    print("Invoice number missing")

# Step 2: Check amount
if invoice.get("amount", 0) > 0:
    print("Invoice amount is valid")
else:
    print("Invalid invoice amount")

# Step 3: Check currency
if invoice.get("currency"):
    print("Currency available")
else:
    print("Currency missing")

print("Invoice processing completed")
