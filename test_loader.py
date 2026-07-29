from code_loader import load_code

documents = load_code(".")

print("Number of files loaded:", len(documents))

if documents:
    print("\nFirst file:")
    print(documents[0].metadata["source"])

    print("\nFirst 500 characters:\n")
    print(documents[0].page_content[:500])