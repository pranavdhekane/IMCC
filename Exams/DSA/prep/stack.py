class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class Stack:
    def __init__(self):
        self.top = None

    def is_empty(self):
        return self.top == None

    def push(self, data):
        new_node = Node(data)
        new_node.next = self.top
        self.top = new_node

    def pop(self):
        if self.is_empty():
            print("Stack underflow")
            return 

        data = self.top.data
        self.top = self.top.next
        return data

    def peek(self):
        if self.is_empty():
            print("Stack is empty")
            return 
        
        return self.top.data

    def display(self):
        if self.is_empty():
            print("Stack is empty")
            return 

        temp = self.top
        while temp:
            print(temp.data)
            temp = temp.next

    def count(self):
        cnt = 0
        curr = self.top
        while curr:
            cnt += 1
            curr = curr.next
        return cnt

def reverse_string(s):
    new_str = str()
    st = Stack()
    for i in s:
        st.push(i)

    while not st.is_empty():
        new_str += st.pop()

    return new_str

def is_balanced(expr):
    a = ('(', '{', '[')
    st = Stack()
    for i in expr:
        if i in a:
            st.push(i)
        else:
            if i == ')':
                if st.peek() == '(':
                    st.pop()
                else:
                    return False
            elif i == ']':
                if st.peek() == '[':
                    st.pop()
                else:
                    return False
            else:
                if st.peek() == '{':
                    st.pop()
                else:
                    return False
    return st.count() == 0

def eval_postfix(s:str):
    arr = s.split(" ")
    st = Stack()
    op = "+-*/"
    for i in arr:
        if i in op:
            num2 = st.pop()
            num1 = st.pop()
            if i == '+':
                st.push(num1 + num2)
            elif i == '-':
                st.push(num1 - num2)
            elif i == '*':
                st.push(num1 * num2)
            else:
                st.push(num1 / num2)
        else:
            st.push(float(i))
    return st.pop() or 0

print(reverse_string("MCA"))
print(is_balanced("{[()]}"))
print(is_balanced("[(])"))
print(is_balanced("(()"))
print(eval_postfix("5 3 + 2 *"))
print(eval_postfix("10 3 -"))