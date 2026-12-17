class Stack():
    def __init__(self,n):
        self.stack = []
        self.size = n
    def push(self,value):
        if len(self.stack) == self.size:
            print("Overflow!")
        else:
            self.stack.append(value)
    def pop(self):
        if len(self.stack) == 0:
            print("Underflow!")
        else:
            return self.stack.pop()
    def display(self):
        print(self.stack)
    def availability(self):
        print(self.size - len(self.stack))
    def top(self):
        print(len(self.stack) - 1)


word = input("Enter a string: ")
s = Stack(len(word))
for i in word:
    s.push(i)

rev = ""
for i in range(len(word)):
    rev += s.pop()
print(rev)