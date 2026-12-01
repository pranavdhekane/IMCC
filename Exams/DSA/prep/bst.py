class Node:
    def __init__(self, data):
        self.data = data
        self.right = None
        self.left = None


class BST:
    def __init__(self):
        self.root = None

    def insert(self, data):
        temp = self.root
        new_node = Node(data)

        if temp is None:
            self.root = new_node
            return
        
        while temp:
            if data < temp.data:
                if temp.left is None:
                    temp.left = new_node
                    return
                else:
                    temp = temp.left
            else:
                if temp.right is None:
                    temp.right = new_node
                    return
                else:
                    temp = temp.right
                

    def search(self, key):
        temp = self.root

        while temp:
            if temp.data == key:
                return True
            elif key < temp.data:
                temp = temp.left
            else:
                temp = temp.right
        else:
            return False

    def minimum(self):
        if self.root is None:
            print("Empty Tree")
            return
        temp = self.root
        while temp.left:
            temp = temp.left

        return temp.data

    def maximum(self):
        if self.root is None:
            print("Empty Tree")
            return
        temp = self.root 
        while temp.right:
            temp = temp.right
        return temp.data

    def inorder(self, rt):
        if rt is None:
            return
        self.inorder(rt.left)
        print(rt.data, end=" ")
        self.inorder(rt.right)

    def postorder(self, rt):
        if rt is None:
            return 
        self.postorder(rt.left)
        self.postorder(rt.right)
        print(rt.data, end=" ")

    def preorder(self, rt):
        if rt is None:
            return
        print(rt.data, end=" ")
        self.preorder(rt.left)
        self.preorder(rt.right)

    def levelorder(self):
        if self.root is None:
            print("empty tree")
            return 

        queue = []
        queue.append(self.root)
        while len(queue) != 0:
            curr = queue.pop(0)
            print(curr.data, end=" ")
            if curr.left:
                queue.append(curr.left)
            if curr.right:
                queue.append(curr.right)

        
    def delete(self, rt, data):
        if rt is None:
            return

        if data < rt.data:
            rt.left = self.delete(rt.left, data)
        elif data > rt.data:
            rt.right = self.delete(rt.right, data)
        else:
            if rt.right is None:
                return rt.left
            if rt.left is None:
                return rt.right

            succ = rt.right
            while succ.left:
                succ = succ.left
            rt.data = succ.data
            rt.right = self.delete(rt.right, succ.data)
        return rt


def count_nodes(root):
    if root is None:
        return 0
    return 1 + count_nodes(root.right) + count_nodes(root.left)

def count_above(root, limit):
    if root is None:
        return 0
    if root.data <= limit:
        return 0 + count_above(root.right, limit)
    return 1 + count_above(root.left, limit) + count_above(root.right, limit)

def height(root):
    if root is None:
        return -1

    return 1 + max(height(root.left), height(root.right))

t = BST()
for i in [150, 100, 200, 75, 125, 175, 250]:
    t.insert(i)

t.inorder(t.root)
print()
t.preorder(t.root)
print()
t.postorder(t.root)
print()
t.levelorder()
print()