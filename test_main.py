from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_home():
    response = client.get("/")
    assert response.status_code == 200

def test_extract_invalid_pdf():
    files = {
        "file": ("test.txt", b"Hello", "text/plain")
    }

    response = client.post("/documents/extract", files=files)

    assert response.status_code == 400

def test_extract_empty_pdf():
    files = {
        "file": ("empty.pdf", b"", "application/pdf")
    }

    response = client.post("/documents/extract", files=files)

    assert response.status_code == 400

def test_invalid_pdf_message():
    files = {
        "file": ("test.txt", b"Hello", "text/plain")
    }

    response = client.post("/documents/extract", files=files)

    assert response.status_code == 400
    assert "detail" in response.json()    

def test_extract_valid_pdf():
    with open("invoice.pdf", "rb") as pdf:
        files = {
            "file": ("invoice.pdf", pdf, "application/pdf")
        }

        response = client.post("/documents/extract", files=files)

    assert response.status_code == 200

    data = response.json()

    assert data["invoice_number"] == "INV101"
    assert data["total_amount"] == 5000
    assert data["currency"] == "INR"


        
