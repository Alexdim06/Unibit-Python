class Calculator:
    def __init__(self):
        self.last_result = None

    def add(self, a, b):
        result = a + b
        self.last_result = result
        return result

    def subtract(self, a, b):
        result = a - b
        self.last_result = result
        return result

    def multiply(self, a, b):
        result = a * b
        self.last_result = result
        return result

    def divide(self, a, b):
        if b == 0:
            raise ValueError("Не може да се дели на нула.")
        result = a / b
        self.last_result = result
        return result
