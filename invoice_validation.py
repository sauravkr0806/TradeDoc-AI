from pydantic import BaseModel

class Invoice(BaseModel):
    invoice_number:str
    total_amount:float
    currency:str
    data : str | None = None

data = {
    "invoice_number": "INV100",
    "total_amount": "5000",
    "currency":"USD"

}

Invoice = Invoice(**data)

print(Invoice)