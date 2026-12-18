"""
Imagine your data pipeline finishes processing a file.

You want multiple things to happen:
- Log the completion.
- Send a notification.
- Update processing metrics.
Should DataPipeline know about all three?

That's the problem Observer Pattern solves.

Core idea: One object publishes an event, and multiple subscribers react to it independently.
"""

from abc import ABC, abstractmethod

class Observer(ABC):
    @abstractmethod
    def update(self, filename):
        pass

class EmailObserver(Observer):
    def update(self, filename):
        print(f"Email: {filename} processed")

class LoggingObserver(Observer):
    def update(self, filename):
        print(f"Log: {filename} processing completed")

class MetricsObserver(Observer):
    metrics_counter = 0 # class attribute
    def update(self, filename):
        print(f"Metric: {filename} metric recorded")
        MetricsObserver.metrics_counter += 1
        print("Total documents processed: {0}".format(MetricsObserver.metrics_counter))

class DataPipeline:
    def __init__(self):
        self.observers = []

    def subscribe(self, observer):
        self.observers.append(observer)

    def unsubsribe(self, observer):
        if observer in self.observers:
            self.observers.remove(observer)

    def notify(self, filename):
        for observer in self.observers:
            observer.update(filename)

    def run(self, filename):
        print(f"Processing {filename}")
        self.notify(filename)


if __name__ == "__main__":
    pipeline = DataPipeline()
    pipeline.subscribe(EmailObserver())
    pipeline.subscribe(LoggingObserver())
    pipeline.subscribe(MetricsObserver())
    
    pipeline.run("customers.csv")
