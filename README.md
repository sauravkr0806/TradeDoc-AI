# TradeDoc AI

### AI-Powered Trade Document Intelligence Prototype

TradeDoc AI is a prototype designed to extract, validate, search, and answer questions from trade documents such as commercial invoices using AI and Natural Language Processing.

## Features

- PDF text extraction using Docling.
- AI-powered invoice information extraction using Qwen 2.5.
- Structured JSON output.
- Data validation using Pydantic.
- Text embeddings using Sentence Transformers.
- Semantic search using cosine similarity.
- Document-based Question Answering (RAG).
- Similarity threshold for filtering irrelevant questions.
- Missing information handling to avoid unsupported answers.
- REST API using FastAPI.
- Interactive API documentation using Swagger UI.
- PDF validation and HTTP error handling.
- Automated API testing using Pytest and HTTPX.

## Technologies Used

- Python
- Docling
- Qwen 2.5
- Ollama
- Sentence Transformers
- Pydantic
- PyTorch
- RAG
- JSON
- FastAPI
- Uvicorn
- Pytest
- HTTPX

## Project Structure

```text
TradeDoc-AI/
│
├── automatic_extraction.py
├── rag_demo.py
├── embedding_demo.py
├── invoice_model.py
├── invoice.pdf
├── error_handling.py
├── main.py
├── test_main.py
└── README.md
```

## How It Works

1. Load a commercial invoice PDF.
2. Extract document text using Docling.
3. Process the extracted information using Qwen 2.5.
4. Generate structured JSON data.
5. Validate extracted fields using Pydantic.
6. Split document text into chunks.
7. Generate embeddings using Sentence Transformers.
8. Retrieve relevant chunks using cosine similarity.
9. Generate answers using Qwen based only on retrieved document content.

## FastAPI Integration

FastAPI provides REST API endpoints for document processing.

### API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | Home endpoint |
| POST | `/documents/upload` | Upload and process a PDF |
| POST | `/documents/extract` | Extract structured invoice data |

### HTTP Status Codes

| Status Code | Description |
|-------------|-------------|
| 200 | Successful request |
| 400 | Invalid or unreadable PDF |
| 422 | Data validation error |
| 500 | Internal processing error |
| 503 | Ollama service unavailable |

### Run FastAPI Server

```bash
python -m uvicorn main:app --reload
```

Open Swagger UI in your browser:

http://127.0.0.1:8000/docs

## Automated Testing

The API is tested using Pytest and FastAPI TestClient.

### Test Coverage

- Home endpoint response.
- Invalid PDF rejection.
- Empty PDF rejection.
- Error response validation.
- Valid PDF extraction and invoice data validation.

### Run Tests

```bash
python -m pytest -v
```

### Test Results

5 tests passed.

Note: The valid PDF extraction test requires Ollama to be running with the Qwen model available.

## Example

**Sample Invoice Information:**

- Seller: ABC Traders
- Buyer: XYZ Imports
- Invoice Number: INV101
- Invoice Date: 20-11-2026
- Currency: INR
- Grand Total: 5000

**Sample Question:**

Who is the seller?

**AI Answer:**

ABC Traders, Gaya, Bihar, India.

## Installation

Install the required Python packages:

```bash
pip install docling sentence-transformers ollama pydantic fastapi uvicorn python-multipart pytest httpx
```

Install Ollama separately and download the model:

```bash
ollama pull qwen2.5:3b
```

## Run the Project

Run invoice extraction:

```bash
python automatic_extraction.py
```

Run semantic document Q&A:

```bash
python rag_demo.py
```

Run embedding demonstration:

```bash
python embedding_demo.py
```

Run FastAPI:

```bash
python -m uvicorn main:app --reload
```

Run automated tests:

```bash
python -m pytest -v
```

## Future Improvements

- Support multiple trade document formats.
- Extract information from commercial invoices, packing lists, and bills of lading.
- Cross-document comparison.
- Letter of Credit compliance checking.
- Automated discrepancy detection and reporting.
- Additional automated API tests.
- Support scanned invoice documents with OCR.

## Author

Saurav Kumar

GitHub: https://github.com/sauravkr0806

LinkedIn: https://www.linkedin.com/in/saurav-kumar-083294376

---

**Note:** This is an academic prototype developed for learning and demonstration purposes. It is not a production-ready trade finance compliance system.