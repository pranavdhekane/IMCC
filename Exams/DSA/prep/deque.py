class Node:
    def __init__(self, data):
        self.data = data 
        self.next = None

class Deque:
    def __init__(self):
        self.front = self.rear = None

    def is_empty(self):
        return self.front == None

    def insert_front(self, data):
        new_node = Node(data)
        if self.is_empty():
            self.front = self.rear = new_node
            return

        new_node.next = self.front
        self.front = new_node

    def insert_rear(self, data):
        new_node = Node(data)
        if self.is_empty():
            self.front = self.rear = new_node
            return

        self.rear.next = new_node
        self.rear = new_node

    def delete_front(self):
        if self.is_empty():
            print("empty")
            return 

        data = self.front.data

        if self.front == self.rear:
            self.front = self.rear = None
        else:
            self.front = self.front.next

        return data

    def delete_rear(self):
        if self.is_empty():
            print("empty")
            return 

        data = self.rear.data

        if self.front == self.rear:
            self.front = self.rear = None
        else:
            temp = self.front
            while temp.next != self.rear:
                temp = temp.next
            temp.next = None
            self.rear = temp

        return data

        