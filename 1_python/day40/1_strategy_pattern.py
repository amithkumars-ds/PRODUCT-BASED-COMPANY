"""
The Strategy Pattern lets you switch between different algorithms 
or behaviours without changing the class that uses them.
"""

from abc import ABC, abstractmethod

class Processor(ABC):
    @abstractmethod
    def process(self, filename):
        pass

class CSVProcessing(Processor):
    def process(self, filename):
        print("Processing CSV...")
        print(f"{filename} processed successfully!")

class JSONProcessing(Processor):
    def process(self, filename):
        print("Processing JSON...")
        print(f"{filename} processed successfully!")

class ParquetProcessing(Processor):
    def process(self, filename):
        print("Processing Parquet...")
        print(f"{filename} processed successfully!")

class DataPipeline:
    def __init__(self, processor_obj: Processor):
        self.processor = processor_obj

    def run(self, file):
        self.processor.process(file)


if __name__ == "__main__":
    pipeline = DataPipeline(CSVProcessing())
    pipeline.run("customers.csv")

    pipeline = DataPipeline(JSONProcessing())
    pipeline.run("customers.json")

    pipeline = DataPipeline(ParquetProcessing())
    pipeline.run("customers.parquet")
