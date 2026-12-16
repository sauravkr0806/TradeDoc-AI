

\# TradeDoc AI

\### AI-Powered Trade Document Intelligence Prototype



TradeDoc AI is a prototype designed to extract, validate, search, and answer questions from trade documents such as commercial invoices using AI and Natural Language Processing.



\## Features



\- PDF text extraction using Docling.

\- AI-powered invoice information extraction using Qwen 2.5.

\- Structured JSON output.

\- Data validation using Pydantic.

\- Text embeddings using Sentence Transformers.

\- Semantic search using cosine similarity.

\- Document-based Question Answering (RAG).

\- Similarity threshold for filtering irrelevant questions.

\- Missing information handling to avoid unsupported answers.



\## Technologies Used



\- Python

\- Docling

\- Qwen 2.5

\- Ollama

\- Sentence Transformers

\- Pydantic

\- PyTorch

\- RAG

\- JSON



\## Project Structure



```text

TradeDoc-AI/

│

├── automatic\_extraction.py

├── rag\_demo.py

├── embedding\_demo.py

├── invoice\_model.py

├── invoice.pdf

├── error\_handling.py

└── README.md

```



\## How It Works



1\. Load a commercial invoice PDF.

2\. Extract document text using Docling.

3\. Process the extracted information using Qwen 2.5.

4\. Generate structured JSON data.

5\. Validate extracted fields using Pydantic.

6\. Split document text into chunks.

7\. Generate embeddings using Sentence Transformers.

8\. Retrieve relevant chunks using cosine similarity.

9\. Generate answers using Qwen based only on retrieved document content.



\## Example



\*\*Sample Invoice Information:\*\*



\- Seller: ABC Traders

\- Buyer: XYZ Imports

\- Invoice Number: INV101

\- Invoice Date: 20-11-2026

\- Currency: INR

\- Grand Total: 5000



\*\*Sample Question:\*\*



Who is the seller?



\*\*AI Answer:\*\*



ABC Traders, Gaya, Bihar, India.



\## Installation



Install the required Python packages:



```bash

pip install docling sentence-transformers ollama pydantic

```



Install Ollama separately and download the model:



```bash

ollama pull qwen2.5:3b

```



\## Run the Project



Run invoice extraction:



```bash

python automatic\_extraction.py

```



Run semantic document Q\&A:



```bash

python rag\_demo.py

```



Run embedding demonstration:



```bash

python embedding\_demo.py

```



\## Future Improvements



\- Support multiple trade document formats.

\- Extract information from commercial invoices, packing lists, and bills of lading.

\- Cross-document comparison.

\- Letter of Credit compliance checking.

\- Automated discrepancy detection and reporting.



\## Author



Saurav Kumar



GitHub: https://github.com/sauravkr0806



LinkedIn: https://www.linkedin.com/in/saurav-kumar-083294376



\---



\*\*Note:\*\* This is an academic prototype developed for learning and demonstration purposes. It is not a production-ready trade finance compliance system.



