# Linked List

## What Is a Linked List?
A **linked list** is a linear data structure where elements (called **nodes**) are connected in sequence using pointers or references instead of being stored side by side in one contiguous block of memory. Each node holds its **data** and a **reference** (`ref` or `next`) to the next node, with the list starting at `head`.

## Properties
- **Dynamic size:** Nodes can be allocated and linked as needed without pre-declaring a fixed capacity.
- **Sequential access:** To reach the `k`-th node, you usually traverse from `head` step by step, so lookup and traversal are O(n).
- **Pointer-based updates:** Inserting or removing a node where you already have the link updates references in O(1) time (though finding the spot can still take O(n)).
- **Extra memory overhead:** Every node stores at least one extra reference alongside its data.
- **Variants:** Singly linked list (one direction), doubly linked list (forward and backward links), and circular linked list (tail loops back to `head`).

## Applications (with Real-Life Examples)
- **Music & video playlists:** Clicking "Next" or "Previous" moves from one track entry to the linked neighbor without shifting the whole queue.
- **Train coaches / freight cars:** Cars are coupled one after another; a car can be uncoupled or inserted at a junction without rebuilding the entire train.
- **Image viewer galleries:** Stepping forward and backward through photos using next/previous links.
- **Memory allocators & free lists:** Operating systems track free memory chunks using linked pointers.
- **Undo/redo chains or history trails:** Linking states sequentially when you do not know how many steps you will record ahead of time.
