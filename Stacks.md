#### Stacks - FILO/LIFO

Can be implemented using arrays and linked lists.

Time complexity of push(), pop(), isempty(), peek(), size() is O(1)

A big benefit of stack using with linked lists is that nodes are stored wherever there is free space in memory, the nodes do not have to be stored contiguously right after each other like in case with arrays. Another good thing is that, when new element is added or removed from list, the rest of the nodes do not have to be shifted.

Creating a stack using linked lists
```
class Node:
  def __init__(self, value):
    self.value = value
    self.next = None

class Stack:
  def __init__(self):
    self.head = None
    self.size = 0

  def push(self, value):
    new_node = Node(value)
    if self.head:
      new_node.next = self.head
    self.head = new_node
    self.size += 1

  def pop(self):
    if self.isEmpty():
      return "Stack is empty"
    popped_node = self.head
    self.head = self.head.next
    self.size -= 1
    return popped_node.value

  def peek(self):
    if self.isEmpty():
      return "Stack is empty"
    return self.head.value

  def isEmpty(self):
    return self.size == 0

  def stackSize(self):
    return self.size

  def traverseAndPrint(self):
    currentNode = self.head
    while currentNode:
      print(currentNode.value, end=" -> ")
      currentNode = currentNode.next
    print()
```

Advantages of using linked lists to implement stacks:
- Dynamic size: the stack can grow and shrink dynamically, unlike with arrays;

Reasons for not using linked lists to implement stacks:
- Extra memory: each stack elements must contain the address to the next element (the next linked list node);
- Readability: the code might be harder to read and write because it is longer;

