from traversal_of_linked_list import LinkedList, Node


def test_print_empty_linked_list(capsys):
    ll = LinkedList()

    ll.print_LL()

    output = capsys.readouterr().out
    assert "Linked List is empty." in output


def test_print_single_node_linked_list(capsys):
    ll = LinkedList()
    ll.head = Node(10)

    ll.print_LL()

    output = capsys.readouterr().out
    assert output == "10\n"


def test_print_multiple_nodes_linked_list(capsys):
    ll = LinkedList()
    first = Node(10)
    second = Node(20)
    third = Node(30)

    ll.head = first
    first.ref = second
    second.ref = third

    ll.print_LL()

    output = capsys.readouterr().out
    assert output == "10\n20\n30\n"
