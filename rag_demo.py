from docling.document_converter import DocumentConverter

# Load invoice PDF
converter = DocumentConverter()
result = converter.convert("invoice.pdf")

# Extract document text
document_text = result.document.export_to_markdown()

# Split document into chunks
chunk_size = 300

chunks = []

for i in range(0, len(document_text), chunk_size):
    chunk = document_text[i:i + chunk_size]
    chunks.append(chunk)

print("\nTotal Chunks:", len(chunks))

for index, chunk in enumerate(chunks):
    print(f"\nChunk {index + 1}:")
    print(chunk)

print("Document loaded successfully!")

print("\nInvoice Document Text:")
print(document_text[:1000])

import ollama



while True:

    question = input("\nAsk a question (type exit to stop): ")

    if question.lower() == "exit":
        print("Document Q&A stopped.")
        break

    import string

# Clean the question
    clean_question = question.lower().translate(
        str.maketrans("", "", string.punctuation)
)

    keywords = clean_question.split()
    stop_words = ["what", "is", "the", "who", "was", "a", "an", "of"]

    keywords = [
    word for word in keywords
    if word not in stop_words
    ]

    print("\nQuestion Keywords:", keywords)

    # relevant_chunks = []

    # for chunk in chunks:
    #     clean_chunk = chunk.lower()

    #     if any(word in clean_chunk for word in keywords):
    #         relevant_chunks.append(chunk)

    # print("\nRetrieved Chunks:", len(relevant_chunks))
    
    chunk_scores = []

    for chunk in chunks:
        clean_chunk = chunk.lower()

        score = sum(
            1 for word in keywords
            if word in clean_chunk
        )

        chunk_scores.append((score, chunk))

    best_chunk = max(chunk_scores, key=lambda item: item[0])

    relevant_chunks = [best_chunk[1]]

    print("\nBest Matching Chunk Score:", best_chunk[0])
    print("Retrieved Chunks:", len(relevant_chunks))

    prompt = f"""
    Answer using only the invoice document below.
    If information is missing, say "Information not found".
    Do not guess.

    Invoice Document:
    {relevant_chunks}

    Question:
    {question}
    """
    response = ollama.chat(
        model="qwen2.5:3b",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    print("\nQwen Answer:")
    print(response["message"]["content"])