class DynamicArray:
    def __init__(self):
        self.array = []

    def insert(self, value):
        self.array.append(value)
        print(f"Inserted {value}")

    def insert_at(self, index, value):
        if 0 <= index <= len(self.array):
            self.array.insert(index, value)
            print(f"Inserted {value} at index {index}")
        else:
            print("Index out of range")

    def delete(self, value):
        if value in self.array:
            self.array.remove(value)
            print(f"Deleted {value}")
        else:
            print("Value not found")

    def delete_at(self, index):
        if 0 <= index < len(self.array):
            removed = self.array.pop(index)
            print(f"Deleted {removed} from index {index}")
        else:
            print("Index out of range")

    def search(self, value):
        if value in self.array:
            print(f"Value {value} found at index {self.array.index(value)}")
        else:
            print("Value not found")

    def display(self):
        print("Array:", self.array)


arr = DynamicArray()
arr.insert(10)
arr.insert(20)
arr.insert_at(1, 15)
arr.display()
arr.delete(20)
arr.delete_at(0)
arr.search(15)
arr.display()
