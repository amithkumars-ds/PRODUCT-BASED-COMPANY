# Liskov Substitution Principle (LSP)
# Definition: Objects of a parent class should be replaceable with objects of its child classes 
# without breaking the correctness of the program.

# In simple terms: A child class must honour the behaviour promised by its parent class.

# Example: Bad Design
class Storage:
    def save(self, data):
        print("Saving data")


class LocalStorage(Storage):
    def save(self, data):
        print("Saving to local disk")


class ReadOnlyStorage(Storage):
    def save(self, data):
        raise NotImplementedError("Cannot save to read-only storage")


# Example: Good Design
class Storage:
    def read(self):
        raise NotImplementedError


class WritableStorage(Storage):
    def save(self, data):
        raise NotImplementedError


class LocalStorage(WritableStorage):
    def save(self, data):
        print("Saving to disk")

    def read(self):
        print("Reading from disk")


class ReadOnlyStorage(Storage):
    def read(self):
        print("Reading from storage")


def backup_data(storage: WritableStorage):
    storage.save("Important data")


if __name__ == "__main__":
    backup_data(LocalStorage())
