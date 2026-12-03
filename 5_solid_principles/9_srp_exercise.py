"""
Scenario: Document Processing System

You're building a document processing application.

A DocumentProcessor class must:
- Read a document from a file.
- Extract its text.
- Count the words.
- Save the extracted text into another file.
- Log the processing result.

Your task: Implement this using a single DocumentProcessor class.
"""

class DocumentProcessor:
    def read_file(self):
        pass

    def extract_text(self):
        pass

    def count_words(self):
        pass

    def save_text(self):
        pass

    def log_result(self):
        pass


"""
Scenario: Requirements change,

Your application is now used by different teams.
1. Documents can be .txt, .pdf, and .docx.
2. Extracted text must be saved as .txt or .json.
3. Logs must be written to a file, not just printed.
4. Word counting must ignore punctuation.
"""

class IngestFile:
    def read_text(self):
        pass

    def read_pdf(self):
        pass

    def read_docs(self):
        pass

class ExtractText:
    def extract_from_pdf(self):
        pass

    def extract_from_text(self):
        pass

    def extract_from_docs(self):
        pass

def count_words():
    pass # this is a simple function so I thought no need of a class

class SaveText:
    def save_to_text(self):
        pass

    def save_to_json(self):
        pass

class Log:
    def write_logs(self):
        pass

    def show_logs(self):
        pass
