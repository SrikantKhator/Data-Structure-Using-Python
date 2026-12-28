# Stack

## What Is a Stack?
A **stack** is a linear data structure where elements are added and removed from only one end, called the **top**. It follows the **LIFO (Last-In, First-Out)** principle—the last item pushed in is the first one popped out.

## Properties
- **LIFO ordering:** Most recent element is always accessed first.
- **Restricted access:** Insertions (`push`) and removals (`pop`) happen at the top; peeking (`peek`/`top`) inspects the top without removing it.
- **Fast core operations:** `push`, `pop`, and `peek` are typically O(1) time.
- **Overflow / underflow awareness:** Fixed-size stacks can overflow when full; any stack underflows if popped while empty.

## Applications (with Real-Life Examples)
- **Undo / Redo:** Pressing `Ctrl+Z` in Word or Figma pops your latest edit.
- **Browser Back button:** Returns you to the most recently visited page before the current one.
- **Call stack:** Tracks active functions so nested calls finish in reverse order.
- **Bracket checking:** Ensures every `(`, `[`, or `{` in code has a matching closing symbol.
- **Backtracking:** Retraces steps when a maze route or search hits a dead end.
