class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None

    def append(self, data):
        new_node = Node(data)

        if self.head is None:
            self.head = new_node
            return

        temp = self.head
        while temp.next:
            temp = temp.next

        temp.next = new_node

    def insert_idx(self, data, idx):
        if idx < 0:
            print("Invalid idx")
            return
        
        new_node = Node(data)

        if idx == 0:
            new_node.next = self.head
            self.head = new_node
        else:
            temp = self.head
            for i in range(idx - 1):
                if temp is None:
                    print("Invalid index")
                    return 
                temp = temp.next

            if temp is None:
                print("Invalid index")
                return 

            new_node.next = temp.next
            temp.next = new_node

    def delete_idx(self, idx):
        if idx < 0:
            print("invalid index")
            return

        if self.head is None:
            print("List is empty")
            return

        if idx == 0:
            self.head = self.head.next
        else:
            temp = self.head
            for i in range(idx - 1):
                if temp is None:
                    print("invlaid index")
                    return
                temp = temp.next

            if temp is None or temp.next is None:
                print("invlaid index")
                return 

            temp.next = temp.next.next

    def delete_val(self, val):
        if self.head is None:
            print("empty list")
            return 

        if self.head.data == val:
            self.head = self.head.next
            return 
        
        prev = self.head
        curr = prev.next
        while curr:
            if curr.data == val:
                prev.next = curr.next
                return

            prev = curr
            curr = curr.next
        else:
            print(f"Value : {val} was not in linkedlist")
        
    def reverse(self):
        prev = None
        curr = self.head

        while curr:
            next = curr.next
            curr.next = prev 
            prev = curr
            curr = next

        self.head = prev

    def middle(self):
        slow = self.head
        fast = self.head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        if slow:
            print(slow.data)
        else:
            print("No middle")

    def display(self):
        temp = self.head
        while temp:
            print(temp.data, end="->")
            temp = temp.next 
        print("None")

l = LinkedList()
l.append(10)
l.append(20)
l.append(30)
l.append(40)
l.display()
l.delete_idx(2)
l.display()
l.delete_val(10)
l.display()
l.delete_val(99)
l.display()
l.reverse()
l.display()

            