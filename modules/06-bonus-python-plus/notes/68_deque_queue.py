from collections import deque

queue = deque(["Ana", "Ben", "Carla"])

print(queue.popleft())
queue.append("Dan")
print(queue)
