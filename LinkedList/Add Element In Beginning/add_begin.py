class Node:
    def __init__(self, data):
        self.data = data
        self.ref = None


class LinkedList:
    def __init__(self):
        self.head = None

    def print_LL(self):
        if self.head is None:
            print("Linked List is empty")
        else:
            n = self.head
            while n is not None:
                print(n.data)
                n = n.ref

    def add_begin(self, data):
        new_node = Node(data)
        new_node.ref = self.head
        self.head = new_node


if __name__ == "__main__":
    ll = LinkedList()
    ll.add_begin(10)
    ll.add_begin(20)
    ll.add_begin(30)
    ll.print_LL()  # Prints 30, 20, 10
