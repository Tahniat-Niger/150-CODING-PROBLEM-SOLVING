# 📚 Data Structures & Algorithms (DSA) Notes

A structured collection of essential Data Structures concepts for coding interviews and problem solving.

---

# 🧠 1. List (Dynamic Array)

### 🔹 Definition
An ordered, mutable collection of elements.

```python
arr = [10, 20, 30]
```

### 🔹 Key Properties
- Ordered ✅
- Index-based access ✅
- Allows duplicates ✅
- Mutable ✅

### 🔹 Time Complexity

| Operation        | Time |
|-----------------|------|
| Access          | O(1) |
| Append          | O(1) |
| Pop (last)      | O(1) |
| Insert (middle) | O(n) |
| Remove (middle) | O(n) |
| Search          | O(n) |

### 🔹 Use Cases
- Random access
- Iteration
- Stack implementation

---

# 🧠 2. Dictionary (HashMap)

### 🔹 Definition
Stores key-value pairs.

```python
d = {"a": 1, "b": 2}
```

### 🔹 Key Properties
- Fast lookup ✅
- Unique keys ✅
- Mutable ✅

### 🔹 Time Complexity

| Operation | Time |
|----------|------|
| Insert   | O(1) |
| Delete   | O(1) |
| Lookup   | O(1) |

### 🔹 Use Cases
- Frequency counting
- Fast lookup
- Mapping data

---

# 🧠 3. Set

### 🔹 Definition
Unordered collection of unique elements.

```python
s = {1, 2, 3}
```

### 🔹 Key Properties
- No duplicates ❌
- Fast membership check ✅

### 🔹 Time Complexity

| Operation | Time |
|----------|------|
| Insert   | O(1) |
| Delete   | O(1) |
| Search   | O(1) |

### 🔹 Use Cases
- Remove duplicates
- Membership testing

---

# 🧠 4. Stack (LIFO)

### 🔹 Definition
Last-In, First-Out structure.

```python
stack = []
stack.append(1)
stack.append(2)
stack.pop()
```

### 🔹 Time Complexity

| Operation | Time |
|----------|------|
| Push     | O(1) |
| Pop      | O(1) |

### 🔹 Use Cases
- Undo operations
- Expression evaluation
- DFS (Depth First Search)

---

# 🧠 5. Queue (FIFO)

### 🔹 Definition
First-In, First-Out structure.

```python
from collections import deque

queue = deque()
queue.append(1)
queue.append(2)
queue.popleft()
```

### 🔹 Time Complexity

| Operation | Time |
|----------|------|
| Enqueue  | O(1) |
| Dequeue  | O(1) |

### 🔹 Use Cases
- BFS (Breadth First Search)
- Scheduling tasks

---

# 🧠 6. Deque (Double-Ended Queue)

### 🔹 Definition
Allows insertion and deletion from both ends.

```python
from collections import deque

dq = deque()
dq.append(1)
dq.appendleft(2)
dq.pop()
dq.popleft()
```

---

# 🧠 7. Heap (Priority Queue)

### 🔹 Definition
Binary heap used for priority-based operations.

```python
import heapq

heap = []
heapq.heappush(heap, 3)
heapq.heappush(heap, 1)
heapq.heappop(heap)
```

### 🔹 Time Complexity

| Operation | Time |
|----------|------|
| Push     | O(log n) |
| Pop      | O(log n) |

### 🔹 Use Cases
- Top K elements
- Scheduling
- Shortest path (Dijkstra)

---

# 🧠 8. Two Pointers Technique

### 🔹 Idea
Use two indices to traverse an array.

```python
left, right = 0, len(arr) - 1
```

### 🔹 Use Cases
- Sorted arrays
- Pair sum problems

---

# 🧠 9. Sliding Window

### 🔹 Idea
Maintain a window over a subarray.

```python
for right in range(len(arr)):
    # adjust left pointer
```

### 🔹 Use Cases
- Subarray problems
- Maximum/minimum window

---

# 🧠 10. Hashing Pattern

### 🔹 Idea
Use hashmap for fast lookup.

```python
seen = {}
```

### 🔹 Use Cases
- Two Sum
- Frequency counting

---

# 🧠 11. Common Patterns Summary

| Problem Type         | Technique |
|---------------------|----------|
| Fast lookup         | HashMap  |
| Order + Index       | List     |
| Unique elements     | Set      |
| DFS / Backtracking  | Stack    |
| BFS                 | Queue    |
| Top K               | Heap     |
| Subarray problems   | Sliding Window |
| Pair problems       | Two Pointers |

---

# 🚀 Final Notes

```
List → ordered, index-based
Dict → fast lookup
Set → unique elements
Stack → LIFO
Queue → FIFO
Heap → priority-based
```

---

# ⭐ Progress Tracker

- [x] List
- [x] Dictionary
- [x] Set
- [x] Stack
- [x] Queue
- [ ] Trees
- [ ] Graphs
- [ ] Dynamic Programming

---

# 📌 Author

-Tahniat
