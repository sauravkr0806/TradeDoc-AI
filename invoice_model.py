from pydantic import BaseModel, ValidationError

class Invoice(BaseModel):
    invoice_number: str
    invoice_date: str
    total_amount: int
    currency: str

invoice = Invoice(
    invoice_number="INV101",
    invoice_date="20-11-2026",
    total_amount=5000,
    currency="INR"
)

print(invoice)



try:
    invalid_invoice = Invoice(
        invoice_number="INV101",
        invoice_date="20-11-2026",
        total_amount="hello",
        currency="INR"
    )
    print(invalid_invoice)

except ValidationError as error:
    print("\nInvalid invoice data:")
    print(error)

try:
    missing_invoice = Invoice(
        invoice_number="INV101",
        invoice_date="20-11-2026",
        total_amount=5000
    )
    print(missing_invoice)

except ValidationError as error:
    print("\nMissing field detected:")
    print(error)    