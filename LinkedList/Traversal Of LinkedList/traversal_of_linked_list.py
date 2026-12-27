class Node:
    def __init__(self, data):
        self.data = data
        self.ref = None


class LinkedList:
    def __init__(self):
        self.head = None

    def print_LL(self):
        if self.head is None:
            print("Linked List is empty.")
        else:
            n = self.head
            while n is not None:
                print(n.data)
                n = n.ref


if __name__ == "__main__":
    ll = LinkedList()
    # Manual wiring just to verify traversal
    first = Node(10)
    second = Node(20)
    third = Node(30)

    ll.head = first
    first.ref = second
    second.ref = third

    ll.print_LL()
