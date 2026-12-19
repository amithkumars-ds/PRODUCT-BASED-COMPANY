"""
Imagine an LLM service

Now you want to add:
- Logging
- Execution time measurement
- Token usage tracking
You could modify LLMService every time, but that creates unnecessary coupling.
"""
import time 

class LLMService:
    def generate(self, prompt):
        return f"LLM response for: {prompt}"

class LoggingDecorator:
    def __init__(self, service):
        self.service = service

    def generate(self, prompt):
        print("Calling LLM...")
        response = self.service.generate(prompt)
        print("LLM call complete...")

        return response

class TimingDecorator:
    def __init__(self, service):
        self.logger = service

    def generate(self, prompt):
        start = time.perf_counter()
        response = self.logger.generate(prompt)

        print(f"Execution time: {time.perf_counter() - start:.5f} seconds")

        return response


if __name__ == "__main__":
    llm = LLMService()
    llm = LoggingDecorator(llm)
    llm = TimingDecorator(llm)

    response = llm.generate("Explain RAG")
    print(response)
