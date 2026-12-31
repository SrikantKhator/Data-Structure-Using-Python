from add_end import LinkedList, Node


def test_node_initialization():
    node = Node(10)

    assert node.data == 10
    assert node.ref is None


def test_linked_list_starts_empty(capsys):
    ll = LinkedList()

    assert ll.head is None
    ll.print_LL()
    assert capsys.readouterr().out == "Linked List is empty\n"


def test_add_end_into_empty_list(capsys):
    ll = LinkedList()

    ll.add_end(10)

    assert ll.head is not None
    assert ll.head.data == 10
    assert ll.head.ref is None

    ll.print_LL()
    assert capsys.readouterr().out == "10\n"


def test_add_end_multiple_items_order(capsys):
    ll = LinkedList()

    ll.add_end(10)
    ll.add_end(20)
    ll.add_end(30)

    assert ll.head.data == 10
    assert ll.head.ref.data == 20
    assert ll.head.ref.ref.data == 30
    assert ll.head.ref.ref.ref is None

    ll.print_LL()
    assert capsys.readouterr().out == "10\n20\n30\n"


def test_add_beging_and_add_end_together(capsys):
    ll = LinkedList()

    ll.add_end(10)
    ll.add_end(20)
    ll.add_beging(5)

    ll.print_LL()
    assert capsys.readouterr().out == "5\n10\n20\n"
