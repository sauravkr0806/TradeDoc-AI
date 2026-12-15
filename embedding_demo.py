from sentence_transformers import SentenceTransformer

# Load embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")

print("Embedding model loaded successfully!")

# Sample sentences
sentences = [
    "ABC Traders is the seller and supplier of the goods.",
    "XYZ Imports is the buyer who purchases the goods.",
    "The invoice total amount is 5000 INR."
]

# Generate embeddings
embeddings = model.encode(sentences)

print("\nEmbeddings generated successfully!")

print("Number of sentences:", len(sentences))
print("Embedding shape:", embeddings.shape)

from sentence_transformers import util

# Compare seller-related sentences
similarity = util.cos_sim(
    embeddings[0],
    embeddings[1]
)

print("\nSemantic Similarity:")
print(similarity.item())

# User question
question = "Who is the seller of the goods?"

# Generate question embedding
question_embedding = model.encode(question)

# Calculate similarity with all sentences
scores = util.cos_sim(
    question_embedding,
    embeddings
)

print("\nQuestion:", question)

for i, score in enumerate(scores[0]):
    print(sentences[i], "->", round(score.item(), 4))

# Find most similar sentence
best_match = scores.argmax().item()

print("\nBest Matching Sentence:")
print(sentences[best_match])