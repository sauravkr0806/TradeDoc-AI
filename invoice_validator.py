from pydantic import BaseModel, Field, field_validator

class Invoice(BaseModel):
    invoice_number: str
    total_amount: float = Field(gt=0)
    currency: str
    date: str | None = None

    @field_validator("invoice_number")
    @classmethod
    def check_invoice_number(cls, value):
        if not value.startswith("INV"):
            raise ValueError("Invalid invoice number")
        return value


data = {
    "invoice_number": "INV101",
    "total_amount": 5000,
    "currency": "INR"
}

invoice = Invoice(**data)

print(invoice)