from menu_stack import pop_element, push


def test_push_appends_element(monkeypatch, capsys):
    stack = []
    monkeypatch.setattr("builtins.input", lambda _: "42")

    push(stack)

    assert stack == ["42"]
    output = capsys.readouterr().out
    assert "['42']" in output


def test_pop_element_from_non_empty_stack(capsys):
    stack = ["10", "20"]

    pop_element(stack)

    assert stack == ["10"]
    output = capsys.readouterr().out
    assert "Removed element: 20" in output
    assert "['10']" in output


def test_pop_element_from_empty_stack(capsys):
    stack = []

    pop_element(stack)

    assert stack == []
    output = capsys.readouterr().out
    assert "Stack is empty" in output
