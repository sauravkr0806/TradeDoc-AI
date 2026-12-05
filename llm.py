invoice = {
    "invoice_number": "INV001",
    "seller": "ABC Exports",
    "amount": 5000,
    "currency": "USD"
}
# print(invoice["invoice_number"])
# print(invoice["seller"])
# print(invoice["amount"])
# print(invoice["amount"], invoice["currency"])

# if invoice["amount"] > 0:
#     print("Valid amount")
# else:
#     print("Invalid amount")

import json

invoice_json = json.dumps(invoice, indent=4)

print(invoice_json)  

with open("invoice.json", "w") as file:
    file.write(invoice_json)

def show_invoice(invoice):
    print("Invoice Number:", invoice["invoice_number"])
    print("Seller:", invoice["seller"])
    print("Amount:", invoice["amount"])
    print("Currency:", invoice["currency"])


show_invoice(invoice)

def get_invoice_amount(invoice):
    return invoice["amount"]

total = get_invoice_amount(invoice)
print("Invoice amount:", total)
