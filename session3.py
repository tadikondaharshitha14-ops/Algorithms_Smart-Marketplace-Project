
class EventBuffer:

    def __init__(self):
        self.capacity = 1
        self.events = [None] * self.capacity
        self.size = 0
        self.copies = 0

    def append(self, event):

        # Double capacity when buffer is full
        if self.size == self.capacity:

            new_capacity = self.capacity * 2
            new_events = [None] * new_capacity

            for i in range(self.size):
                new_events[i] = self.events[i]
                self.copies += 1

            self.events = new_events
            self.capacity = new_capacity

        self.events[self.size] = event
        self.size += 1

        print(
            "Event:", event,
            "| Size:", self.size,
            "| Capacity:", self.capacity,
            "| Total copies:", self.copies
        )


# Create event buffer
buffer = EventBuffer()

# Add marketplace events
events = [
    "Search",
    "View",
    "Purchase",
    "Search",
    "View",
    "Purchase",
    "Search",
    "View"
]

for event in events:
    buffer.append(event)

print("\nTotal events:", buffer.size)
print("Final capacity:", buffer.capacity)
print("Total copied elements:", buffer.copies)
