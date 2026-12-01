# Example: Bad Design

class DocumentProcessor:

    def extract_text(self, file_path):
        print(f"Extracting text from {file_path}")

    def clean_text(self, text):
        print("Cleaning document text")

    def generate_embeddings(self, text):
        print("Generating embeddings")

    def save_to_vector_db(self, embeddings):
        print("Saving embeddings to vector database")

    def send_notification(self, message):
        print(f"Notification: {message}")

# Refactored to Good Design

class DocumentProcessor:
    def extract_text(self, file_path):
        print(f"Extracting text from {file_path}")

    def clean_text(self, text):
        print("Cleaning document text")

class EmbeddingGenerator:
    def generate_embeddings(self, text):
        print("Generate embeddings")

class VectorStore:
    def save_to_vector_db(self, embeddings):
        print("Saving embeddings to vector database")

class Notification:
    def send_notification(self, message):
        print(f"Notification: {message}")
