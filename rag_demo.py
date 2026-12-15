from docling.document_converter import DocumentConverter
from sentence_transformers import SentenceTransformer, util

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

# Load embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")

# Generate embeddings for document chunks
chunk_embeddings = model.encode(chunks)

print("\nDocument embeddings generated successfully!")

import ollama



while True:

    question = input("\nAsk a question (type exit to stop): ")

    if question.lower() == "exit":
        print("Document Q&A stopped.")
        break

    # Generate question embedding
    question_embedding = model.encode(question)

    print("\nQuestion embedding generated successfully!") 

    if question.lower() == "exit":
        print("Document Q&A stopped.")
        break

#     import string

# # Clean the question
#     clean_question = question.lower().translate(
#         str.maketrans("", "", string.punctuation)
# )

#     keywords = clean_question.split()
#     stop_words = ["what", "is", "the", "who", "was", "a", "an", "of"]

#     keywords = [
#     word for word in keywords
#     if word not in stop_words
#     ]

#     print("\nQuestion Keywords:", keywords)

    
    
#     chunk_scores = []

#     for chunk in chunks:
#         clean_chunk = chunk.lower()

#         score = sum(
#             1 for word in keywords
#             if word in clean_chunk
#         )

#         chunk_scores.append((score, chunk))

#     best_chunk = max(chunk_scores, key=lambda item: item[0])

#     relevant_chunks = [best_chunk[1]]

#     print("\nBest Matching Chunk Score:", best_chunk[0])
#     print("Retrieved Chunks:", len(relevant_chunks)) 


# Calculate semantic similarity
    scores = util.cos_sim(
    question_embedding,
    chunk_embeddings
    )

    # # Find the best matching chunk
    # best_chunk_index = scores.argmax().item()

    # best_score = scores[0][best_chunk_index].item()

    # relevant_chunks = [chunks[best_chunk_index]]

    # print("\nBest Similarity Score:", round(best_score, 4))
    # print("Retrieved Chunks:", len(relevant_chunks))

# Retrieve top 2 matching chunks
    # top_results = scores[0].topk(
    #     k=min(2, len(chunks))
    # )

    # relevant_chunks = [
    #     chunks[index]
    #     for index in top_results.indices.tolist()
    # ]

    # print("\nTop Similarity Scores:", top_results.values.tolist())
    # print("Retrieved Chunks:", len(relevant_chunks))

# Set similarity threshold
    similarity_threshold = 0.30

# Find best similarity score
    best_score = scores.max().item()

    print("\nBest Similarity Score:", round(best_score, 4))

# Check similarity threshold
    if best_score < similarity_threshold:
        print("\nInformation not found in the invoice document.")
        continue

# Retrieve top 2 matching chunks
    top_results = scores[0].topk(
        k=min(2, len(chunks))
    )

    relevant_chunks = [
        chunks[index]
        for index in top_results.indices.tolist()
]

    print("\nTop Similarity Scores:", top_results.values.tolist())
    print("Retrieved Chunks:", len(relevant_chunks))

    # prompt = f"""
    # Answer using only the invoice document below.
    # If information is missing, say "Information not found".
    # Do not guess.

    # Invoice Document:
    # {relevant_chunks}

    # Question:
    # {question}
    # """

    prompt = f"""
    You are a Trade Document Intelligence Assistant.

    Rules:
    1. Answer using only the provided invoice document.
    2. Do not use external knowledge.
    3. Do not assume or invent information.
    4. If the answer is not explicitly available,
       say "Information not found in the invoice document."
    5. Keep the answer short and factual.

    Invoice Document:
    {relevant_chunks}

    Question:
    {question}

    Answer:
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