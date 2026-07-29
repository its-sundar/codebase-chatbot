from code_loader import load_code
from vector_store import create_vector_store

print("Loading code...")

documents = load_code(".")

print(f"Loaded {len(documents)} files")

print("Creating vector store...")

vector_store = create_vector_store(documents)

print("Vector store created successfully!")

