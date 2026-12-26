def push(stack):
    element = input("Enter the element: ")
    stack.append(element)
    print(stack)


def pop_element(stack):
    if not stack:
        print("Stack is empty")
    else:
        removed = stack.pop()
        print("Removed element:", removed)
        print(stack)


def main():
    stack = []
    while True:
        print("Select the operation: 1.push 2.pop 3.quit")
        raw_choice = input().strip()
        if not raw_choice.isdigit():
            print("Enter the correct operation")
            continue

        choice = int(raw_choice)
        if choice == 1:
            push(stack)
        elif choice == 2:
            pop_element(stack)
        elif choice == 3:
            break
        else:
            print("Enter the correct operation")


if __name__ == "__main__":
    main()
