import random

class Queue:
    def __init__(self):
        self.items = []

    def enqueue(self, item):
        self.items.append(item)

    def dequeue(self):
        if not self.is_empty():
            removed_item = self.items.pop(0)
            return removed_item
        else:
            return None

    def peek(self):
       if not self.is_empty():
           return self.items[0]
       else:
           return None

    def is_empty(self):
        return len(self.items) == 0

    def select_and_announce_winner(self):
        """
        Randomly selects a winner from the queue.
        Dequeues all items up to and including the winner.
        Returns the name of the winning customer.
        """
        
        if self.is_empty():
            return None
        
        winner_index = random.randint(0, len(self.items) - 1)
        winner = self.items[winner_index]
        
        # Dequeue all items up to and including the winner
        for _ in range(winner_index + 1):
            self.dequeue()
        
        return winner
