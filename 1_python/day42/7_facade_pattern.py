"""
Core idea: Provide a simple interface to a complex subsystem.

This is particularly useful in production applications where one operation involves multiple components.

Without a Facade, the caller needs to coordinate all five components.
    loader = DocumentLoader()
    splitter = TextSplitter()
    embedder = EmbeddingService()
    retriever = VectorRetriever()
    llm = LLMService()
    documents = loader.load()
    chunks = splitter.split(documents)
    vectors = embedder.embed(chunks)
    context = retriever.retrieve(vectors)
    response = llm.generate(context)
"""
import time

class DocumentLoader:
    def load(self):
        time.sleep(2)
        print("documents loaded successfully")

class TextSplitter:
    def split(self, documents):
        time.sleep(2)
        print("documents split successfully")

class EmbeddingService:
    def embed(self, chunks):
        time.sleep(2)
        print("embeddings generated successfully")

class VectorRetriever:
    def retrieve(self, vectors):
        time.sleep(2)
        print("retrieval of top-K complete")

class LLMService:
    def generate(self, context):
        time.sleep(2)
        print("output generated successfully")

class RAGFacade:
    def __init__(self, loader,
                 splitter, embedder,
                 retriever, llm):
        self.loader = loader
        self.splitter = splitter
        self.embedder = embedder
        self.retriever = retriever
        self.llm = llm

    def ask(self, query):
        documents = self.loader.load()
        chunks = self.splitter.split(documents)
        vectors = self.embedder.embed(chunks)
        context = self.retriever.retrieve(vectors)

        return self.llm.generate(context)


if __name__ == "__main__":
    loader = DocumentLoader()
    splitter = TextSplitter()
    embedder = EmbeddingService()
    retriever = VectorRetriever()
    llm = LLMService()

    rag = RAGFacade(loader, splitter, embedder, retriever, llm)
    response = rag.ask("Explain LLM")
