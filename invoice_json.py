import json

# Step 1: Invoice data
invoice = {
    "invoice_number": "INV101",
    "date": "20-11-2026",
    "amount": 5000,
    "currency": "INR"
}

# Step 2: Dictionary to JSON string
json_data = json.dumps(invoice, indent=4)

print("Invoice JSON:")
print(json_data)

# Step 3: Save JSON into a file
with open("invoice.json", "w") as file:
    json.dump(invoice, file, indent=4)

print("Invoice JSON saved successfully")


# Step 4: Read JSON file

with open("invoice.json", "r") as file:
    data = json.load(file)

print("Reading Invoice Data:")
print(data)

# Step 5: Error Handling

try:
    with open("invoice.json", "r") as file:
        data = json.load(file)

    print("Invoice data loaded successfully")
    print(data)

except FileNotFoundError:
    print("Error: Invoice file not found")

except json.JSONDecodeError:
    print("Error: Invalid JSON format")

# Step 6: Invoice Data Validation

if data["invoice_number"]:
    print("Invoice number is available")

if data["amount"] > 0:
    print("Invoice amount is valid")

if data["currency"]:
    print("Currency is available")

currency = data.get("currency")

if currency:
    print("Currency:", currency)
else:
    print("Currency is missing")    

# Check missing invoice fields

invoice_date = data.get("date")

if invoice_date:
    print("Invoice date:", invoice_date)
else:
    print("Invoice date is missing")    
