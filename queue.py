'''
Queue
from queue import queue
insertion - enqueue () - put()
deletion - dequeue () - get()
isEmpty
isFull'''

#insertion of elements using queue
'''from queue import Queue
q=Queue()
n=int(input("enter no of elements:"))
for i in range(n):
    val=int(input("enter value:"))
    q.put(val)
print("Queue  elements:")
for i in range(q.qsize()):
    val=q.get()
    print(val,end=' ')
    q.put(val)'''

#delete of elements using queue / queue empty

'''from queue import Queue
q=Queue()
n=int(input("enter no of elements:"))
for i in range(n):
    val=int(input("enter value:"))
    q.put(val)
while not q.empty():
    print(q.get(),":deleted")
print("Queue empty")'''

#insert element in a fixed queue
from queue import Queue
q=Queue(3)
n=int(input("enter noof elements:"))
for i in range(n):
    val=int(input("enter value:"))
    if not q.full():
        q.put(val)
    else:
        print("queue is full")
if q.full():
    print("Queue is full")
print("Queue:",list(q.queue))



    
