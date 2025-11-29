import heapq
import itertools

class EventEngine:
    def __init__(self):
        self.time = 0
        self.queue = []
        self.counter = itertools.count()  # unique counter to break ties

    def schedule(self, time, callback, args=()):
        # Add a unique counter as the second element to prevent Packet comparison
        count = next(self.counter)
        heapq.heappush(self.queue, (time, count, callback, args))

    def run(self):
        while self.queue:
            time, _, callback, args = heapq.heappop(self.queue)
            self.time = time
            callback(*args)
