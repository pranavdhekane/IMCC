class Node:
    def __init__(self, data):
        self.next = None
        self.data = data 

class CircularQueue:
    def __init__(self):
        self.front = self.rear = None

    def is_empty(self):
        return self.front == None

    def enqueue(self, data):
        new_node = Node(data)

        if self.is_empty():
            self.front = self.rear = new_node
            self.rear.next = self.front
            return 

        new_node.next = self.front 
        self.rear.next = new_node
        self.rear = new_node

    def dequeue(self):
        if self.is_empty():
            print("Empty queue")
            return 

        data = self.front.data
        if self.front == self.rear:
            self.front = self.rear = None 
        else:
            self.rear.next = self.front.next
            self.front = self.front.next
        return data

    def display(self):
        if self.is_empty():
            print("empty queue")
            return
        temp = self.front
        print(temp.data, end=" ")
        temp = temp.next 
        while temp != self.front:
            print(temp.data, end=" ")
            temp = temp.next 

        print()