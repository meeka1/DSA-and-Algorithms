# Monotonic queues

# Deque (deck)

from collections import deque

people = ["Shrava", "Kleo", "Meeka"]

queue = deque(people)  # just converts a list to a deque type

queue.append("Bowser")  # append to the right

queue.appendleft("Daisy")  # append to the right

print(queue)

queue.rotate(-1)  # move everything one to the left (arg n = number of rotations, if "-" sign - then means 'to the left')
print(queue)

queue.extendleft(['Shy Guy', 'Yoshi'])
print(queue)

queue.reverse()  # flip the queue completely
print(queue)