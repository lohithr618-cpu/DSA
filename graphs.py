'''
GRAPHS

unweighted
weighted
directed undirected
BFS
DFS
shortst path
'''

#create a graph and connect the nodes
'''n=int(input("enter no of vertices:"))
e=int(input("enter no of edges:"))
vertices = input("enter vertices:").split()
graph={}
for v in vertices:
    graph[v]=[]
for i in range(e):
    e,v=input("enter edge:").split()
    graph[e].append(v)
    graph[v].append(e)
for v in graph:
    print(v,'->',graph[v])'''

#connecting vertices with weights
'''n=int(input("enter no of vertices:"))
e=int(input("enter no of edges:"))
vertices = input("enter vertices:").split()
graph={}
for v in vertices:
    graph[v]=[]
for i in range(e):
    e,v,w=input("enter edge:").split()
    w=int(w)
    graph[e].append((v,w))
    graph[v].append((e,w))
for v in graph:
    print(v,'->',graph[v])'''

#DFS --- stack

'''n=int(input("Enter no.of nodes:"))
e=int(input("Enter no.of edges:"))
vertices=input("Enter vertices:").split()
graph={}
for v in vertices:
    graph[v]=[]
for i in range(e):
    e,v,w=input("Enter e-v-w :").split()
    graph[e].append((v,int(w)))
    graph[v].append((e,int(w)))
start=input("Enter starting node:")
visited=[]
def dfs(node):
    print(node, end=" ")
    visited.append(node)
    for v,w in graph[node]:
        if v not in visited:
            dfs(v)
dfs(start)'''

#DFS - WEIGHT CAL

n=int(input("Enter no.of nodes:"))
e=int(input("Enter no.of edges:"))
vertices=input("Enter vertices:").split()
graph={}
for v in vertices:
    graph[v]=[]
for i in range(e):
    e,v,w=input("Enter e-v-w :").split()
    graph[e].append((v,int(w)))
    graph[v].append((e,int(w)))
start=input("Enter starting node:")
end=input("Enter ending node:")
path=[]
def dfs(node, cost):
    path.append(node)
    if node==end:
        print("path:"," ".join(path))
        print("cost",cost)
    else:
        for v,w in graph[node]:
            if v not in path:
                dfs(v,cost+w)
dfs(start,0)

