"""
Core Idea: Delegate object creation to a factory instead of creating objects
directly throughout your application.
"""
from abc import ABC, abstractmethod

class Processor(ABC):
    @abstractmethod
    def process(self, filename):
        pass

class ProcessFactory:
    @staticmethod
    def get_processor(filename):
        if filename.lower().endswith(".csv"):
            return CSVProcessor()
        elif filename.lower().endswith(".json"):
            return JSONProcessor()
        elif filename.lower().endswith(".parquet"):
            return ParquetProcessor()

        raise ValueError("Unsupported file format")

class CSVProcessor(Processor):
    def process(self, filename):
        print(f"CSV processing completed: {filename}")

class JSONProcessor(Processor):
    def process(self, filename):
        print(f"JSON processing completed: {filename}")

class ParquetProcessor(Processor):
    def process(self, filename):
        print(f"Parquet processing completed: {filename}")

class DataPipeline:
    def __init__(self, process_obj: Processor):
        self.processor = process_obj

    def run(self, filename):
        self.processor.process(filename)


if __name__ == "__main__":

    files = [
        "customers.csv",
        "customers.json",
        "customers.parquet",
        "customers.xml",
        "fault_tolerant.json"
        ]

    for filename in files:
        try:
            processor = ProcessFactory.get_processor(filename)
            pipeline = DataPipeline(processor)
            pipeline.run(filename)

        except ValueError as e:
            print(f"Error: {e}")
