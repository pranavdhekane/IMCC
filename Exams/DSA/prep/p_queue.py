class Node:
    def __init__(self, data, pri):
        self.next = None
        self.data = data 
        self.priority = pri


class PriorityQueue:
    def __init__(self):
        self.front = None

    def is_empty(self):
        return self.front == None

    def enqueue(self, data, pri):
        new_node = Node(data, pri)
        if self.is_empty():
            self.front = new_node
            return 
        
        if pri < self.front.priority:
            new_node.next = self.front
            self.front = new_node
            return 

        temp = self.front
        while temp.next and temp.next.priority <= pri:
            temp = temp.next

        new_node.next = temp.next
        temp.next = new_node

    def dequeue(self):
        if self.is_empty():
            print("Empty queue")
            return 
        data = self.front.data
        self.front = self.front.next
        return data
    

