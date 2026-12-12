#priority queue with helping queue
import heapq
pq=[]
n= int(input("enter no of elements:"))
for i in range(n):
    val=int(input("enter value"))
    heapq.heappush(pq,val)
print("printing queue",pq)
while len(pq)>0:
    print(heapq.heappop(pq))
