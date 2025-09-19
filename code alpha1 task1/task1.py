class SimpleStorage:
    def __init__(self):
        self.value = 0

    def increment(self):
        self.value += 1

    def decrement(self):
        if self.value > 0:
            self.value -= 1
        else:
            raise ValueError("Value cannot be negative")

    def get_value(self):
        return self.value


# Example usage
s = SimpleStorage()
s.increment()
s.increment()
print("Value after increment:", s.get_value())  # 2
s.decrement()
print("Value after decrement:", s.get_value())  # 1
