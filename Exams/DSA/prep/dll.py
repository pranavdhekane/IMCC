
def insert_idx(self, data, idx):
    new_node = Node(data)
    if idx < 0:
        print("invalid index")
        return 

    if idx == 0:
        if is_empty():
            self.head = new_node

        else :
            new_node.next = self.head 
            self.head.prev = next_node
            self.head = new_node

    else:
        temp = self.head
        for _ in range(idx-1):
            if temp is None:
                print("Invlaid index")
                return 

            temp = temp.next

        if temp is None:
            print("invlaid index")
            return 

        new_node.next = temp.next
        temp.next.prev = new_node
        temp.next = new_node
        new_node.prev = temp

def delete_val(self, val):
    if idx < 0:
        print("invalid index")
        return 


    