import logging
from pydantic import BaseModel, Field, ValidationError

logging.basicConfig(level=logging.INFO)

class Invoice(BaseModel):
    invoice_number: str
    total_amount: float = Field(gt=0)
    currency: str

logging.info("TradeDoc AI started")

data = {
    "invoice_number": "INV101",
    "total_amount": 5000,
    "currency": "INR"
}

try:
    invoice = Invoice(**data)
    logging.info("Invoice validation successful")
    print(invoice)

except ValidationError:
    logging.error("Invoice validation failed")