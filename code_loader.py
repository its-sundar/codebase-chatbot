from pathlib import Path
from langchain_core.documents import Document


def load_code(folder_path):
    documents = []

    extensions = [
        ".py",
        ".js",
        ".java",
        ".cpp",
        ".c",
        ".html",
        ".css",
        ".md",
    ]

    for file in Path(folder_path).rglob("*"):

        # Ignore virtual environment
        if ".venv" in str(file):
            continue

        # Ignore cache files
        if "__pycache__" in str(file):
            continue

        # Ignore Git folder
        if ".git" in str(file):
            continue

        # Ignore hidden files
        if file.name.startswith("."):
            continue

        # Load only supported code files
        if file.suffix in extensions:
            try:
                text = file.read_text(
                    encoding="utf-8",
                    errors="ignore"
                )

                documents.append(
                    Document(
                        page_content=text,
                        metadata={
                            "source": str(file)
                        }
                    )
                )

            except Exception:
                pass

    return documents