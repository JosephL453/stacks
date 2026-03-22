class Stack:
    def __init__(self, n):
        self.stack = []
        self.n = n
    
    def push(self, k):
        if len(self.stack) >= self.n:
            print("Stack Is Full")
        else:
            self.stack.append(k)
            print(self.stack)
    def pop(self):
        if len(self.stack) == 0:
            print("Stack Is Empty")
        else:
            self.stack.pop(-1)
            print(self.stack)
    def top(self):
        if len(self.stack) == 0:
            print("Stack Is Empty")
        return self.stack[-1]

obj1 = Stack(3)
obj1.push(5)
print(obj1.top())
obj1.push(6)
obj1.push(7)
obj1.pop()
obj1.push(5)
obj1.push(5)