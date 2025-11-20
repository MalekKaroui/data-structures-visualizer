class Stack:
    def __init__(self):
        self.items = []

    def push(self, value):
        self.items.append(value)

    def pop(self):
        if self.items:
            return self.items.pop()
        return "Stack is empty"

    def peek(self):
        if self.items:
            return self.items[-1]
        return "Stack is empty"

    def size(self):
        return len(self.items)
