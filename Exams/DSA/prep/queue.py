from stack import Stack

class Node:
    def __init__(self, data):
        self.next = None
        self.data = data 

class Queue:
    def __init__(self):
        self.front = self.rear = None

    def is_empty(self):
        return self.front == None

    def enqueue(self, data):   
        new_node = Node(data)
        if self.is_empty():
            self.front = self.rear = new_node
        else:
            self.rear.next = new_node
            self.rear = new_node

    def dequeue(self):
        if self.is_empty():
            print("empty queue")
            return 

        data = self.front.data
            
        if self.front == self.rear:
            self.front = self.rear = None
            return data

        self.front = self.front.next
        return data 

    def peek(self):
        if self.is_empty():
            print("empty queue")
            return 

        return self.front.data

    def display(self):
        if self.is_empty():
            print("empty queue")
            return 

        temp = self.front
        print(temp.data, end=" ")
        while temp != self.rear:
            temp = temp.next
            print(temp.data, end=" ")
        print()


def reverse_queue(q:Queue):
    st = Stack()
    while not q.is_empty():
        st.push(q.dequeue())

    while not st.is_empty():
        q.enqueue(st.pop())


q = Queue()
q.enqueue(10)
q.enqueue(20)
q.enqueue(30)
q.display()
q.dequeue()
q.dequeue()
q.dequeue()
q.display()
q.dequeue()
q.enqueue(99)
q.display()
print()