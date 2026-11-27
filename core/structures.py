
from collections import deque



class Queue:

    def __init__(self):
         self.items = deque()


    def enqueue(self, item):
        self.items.append(item)

   
    def dequeue(self):

        if self.is_empty():
            return None

        return self.items.popleft()

   
    def peek(self):

        if self.is_empty():
            return None

        return self.items[0]

   
    def is_empty(self):
        return len(self.items) == 0

    
    def size(self):
        return len(self.items)

   
    def remove(self, item):

        try:
            self.items.remove(item)
            return True

        except ValueError:
            return False

   
    def display(self):
        return list(self.items)



class Stack:

    def __init__(self):
        self.items = []

   
    def push(self, item):
        self.items.append(item)

   
    def pop(self):

        if self.is_empty():
            return None

        return self.items.pop()

    
    def peek(self):

        if self.is_empty():
            return None

        return self.items[-1]

   
    def is_empty(self):
        return len(self.items) == 0

    
    def size(self):
        return len(self.items)

   
    def display(self):
        return self.items.copy()



if __name__ == "__main__":
 
    
    print("\nCAMPUSCONNECT - QUEUE TEST")

    request_queue = Queue()

    request_queue.enqueue("Rahul")
    request_queue.enqueue("Priya")
    request_queue.enqueue("Arjun")

    print("Pending requests:", request_queue.display())

    print("First request:", request_queue.peek())

    print("Processing request:", request_queue.dequeue())

    print("Remaining requests:", request_queue.display())

    print("Queue size:", request_queue.size())


   
    print("\nCAMPUSCONNECT - STACK TEST")

    history = Stack()

    history.push("Changed Bio")
    history.push("Created Post")
    history.push("Updated Profile")

    print("Action history:", history.display())

    print("Latest action:", history.peek())

    print("Undo action:", history.pop())

    print("Remaining history:", history.display())

    print("Stack size:", history.size())
