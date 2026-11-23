#STACK DATA STRUCTURE

'''LIFO - last in first out


insert -push - append()
delete - pop- pop()
peek()'''

#push operation
'''stack=[]
n=int(input("enter number of elements: "))
for i in range(n):
    val=int(input("enter a value:"))
    stack.append(val)
print("stack:",stack)'''

#push operation delete last element
'''stack=[]
n=int(input("enter number of elements: "))
for i in range(n):
    val=int(input("enter a value:"))
    stack.append(val)
print("stack:",stack)
print("peek:",stack[-1])
if len(stack)==0:
    print("stack empty !!!")
else:
    print("delete element:",stack.pop())
print("stack:",stack)
print("peek:",stack[-1])'''

#push operation delete all values till stack empty
'''stack=[]
n=int(input("enter number of elements:"))
for i in range(n):
    val=int(input("enter a value:"))
    stack.append(val)
    print("stack:",stack)
while len(stack)>0:
    print(stack.pop(),"deleted")
print("stack empty:",stack)'''

#push operation till overflow
'''stack=[]
size= int(input("enter size"))
n=int(input("enter number of elements:"))
for i in range(n):
    val=int(input("enter a value"))
    if len(stack)==size:
        print("stack overflow....")
    else:
        stack.append(val)
        print(val,"inserted")
print("stack:",stack)'''

#push operation and merge 2 stacks  1 3 5 - 2 4 6 -->1 2 3 4 5 6
'''stack1=[]
stack2=[]

n=int(input("enter no of elements:"))
for i in range(n):
    val=int(input("enter a value:"))
    stack1.append(val)
print("stack1:",stack1)

for i in range(n):
    val=int(input("enter a value:"))
    stack2.append(val)

print("stack2:",stack2)
stack1.extend(stack2)
stack1.sort()
print(stack1)'''


#push operation and merge in another method
'''stack1=[]
stack2=[]
stack3=[]

n=int(input("enter no of elements:"))
for i in range(n):
    val=int(input("enter a value:"))
    stack1.append(val)
print("stack1:",stack1)

for i in range(n):
    val=int(input("enter a value:"))
    stack2.append(val)

print("stack2:",stack2)
stack1.extend(stack2)
stack1.sort()
print("final stack",stack1)


i,j=0,0
while i<len(stack1)and j<len(stack2):
    if stack1[i]<stack2[j]:
        stack3.append(stack1[i])
        i+=1
    else:
        stack3.append(stack2[j])
        j+=1
while i<len(stack1):
    stack3.append(stack1[i])
    i+=1
while j<len(stack2):
    stack3.append(stack2[j])
    j+=1
print("merged stack:",stack3)'''


