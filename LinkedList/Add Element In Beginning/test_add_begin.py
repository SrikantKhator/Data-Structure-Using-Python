from add_begin import LinkedList, Node


def test_node_initialization():
    node = Node(10)

    assert node.data == 10
    assert node.ref is None


def test_linked_list_starts_empty(capsys):
    ll = LinkedList()

    assert ll.head is None
    ll.print_LL()
    assert capsys.readouterr().out == "Linked List is empty\n"


def test_add_begin_into_empty_list(capsys):
    ll = LinkedList()

    ll.add_begin(10)

    assert ll.head is not None
    assert ll.head.data == 10
    assert ll.head.ref is None

    ll.print_LL()
    assert capsys.readouterr().out == "10\n"


def test_add_begin_multiple_items_order(capsys):
    ll = LinkedList()

    ll.add_begin(10)
    ll.add_begin(20)
    ll.add_begin(30)

    assert ll.head.data == 30
    assert ll.head.ref.data == 20
    assert ll.head.ref.ref.data == 10
    assert ll.head.ref.ref.ref is None

    ll.print_LL()
    assert capsys.readouterr().out == "30\n20\n10\n"
