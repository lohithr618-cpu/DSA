'''
collection in queue
1. Counter
2. defaultDict
3. OrdereDict
4. deque
5. namedtuple
6. ChainMap
7. UserDict
8. UserList
9. UserString
'''

#Counter
'''
from collections import Counter
nums=input("enter numbers:").split()
c=Counter(nums)
print("Counter:",c)'''

'''from collections import Counter
nums=input("enter numbers:").split()
c=Counter(nums)
print("counter:",c)
print("most common :",c.most_common(2))'''

#defaultDict
'''from collections import defaultdict
d=defaultdict(int)
n=int(input("enter no of elements:"))
for i in range(n):
    val=input("enter values")
    d[val]+=1
print("Dictonary:",dict(d))'''

#OredreDict
'''from collections import OrderedDict
d=OrderedDict()
n=int(input("enter no of elements:"))
for i in range(n):
    key=input("enter key:")
    val=input("enter value:")
    d[key]=val
print("Ordered Dictonary:",d)'''

#namedtuple
'''from collections import namedtuple
Student=namedtuple("Student",["name","age","marks"])
name=input("enter name:")
age=int(input("enter age:"))
marks=int(input("enter marks:"))
s=Student(name,age,marks)
print("Student:",s)
print("marks",s.marks)
print("Age:",s.age)'''

#ChainMap
'''from collections import ChainMap
d1={}
d2={}
n=int(input("enter number of elements in d1:"))
for i in  range(n):
    key=input("enter key:")
    val=input("enter value:")
    d1[key]=val
n=int(input("enter number of elements in d2:"))
for i in  range(n):
    key=input("enter key:")
    val=input("enter value:")
    d2[key]=val
c=ChainMap(d1,d2)
print("1st dictionary:",d1)
print("2nd dictionary:",d2)
print("chainmap:",c)'''

#UserDict
'''from collections import UserDict
class MyDict(UserDict):
    def add_data(self,key,value):
        self.data[key]=value
d=MyDict()
n=int(input("Enter no of elements: "))
for i in range(n):
    key=input("enter key")
    value=input("Enter value")
    d.add_data(key,value)
print("Disctionary:",d)'''


'''from collections import UserList
class MyList(UserList):
    def add_element(self,value):
        self.data.append(value)
l=MyList()
numbers=input("Enter numbers").split()
for i in numbers:
    l.add_element(i)
print("List:",l)'''

#user string
'''from collections import UserString
s= UserString(input("Enter string : "))
x=input("enter prefix:")
y=input("enter suffix:")
print("starts with :",s.startswith(x))
print("ends with:",s.endswith(y))'''

'''
import queue
1. insert -append()- default right side
2. insert - appendleft() - only left side
3. delete - pop() = default right side
4. delete - popleft() - only left side
5. add elements - extend() - default right side
6. add elements - extendleft () - only left side
7. remove() - specific elements - delete
8. reverse()- reeverse the queue
9. rotate()- 1 2 3 4 5,2: 4 5 1 2 3 / anti clockwise -2
             1 2 3 4 5,-2 : 3 4 5 1 2 / clockwise
10. count() - count the occur
11. index() - element position
12. insert(0,0)
13. clear()
14. copy() - duplicate data creation'''

#deque operations
#append and appendleft
'''from collections import deque
d= deque(map(int,input("enter elements").split()))
val=int(input("enter value to append right:"))
d.append(val)
print("deque :",d)
val=int(input("enter value to append left :"))
d.appendleft(val)
print("Deque:",d)'''

#pop and popleft
'''from collections import deque
d= deque(map(int,input("enter elements").split()))
val=int(input("enter value to append right:"))
d.append(val)
print("deque :",d)
val=int(input("enter value to append left :"))
d.appendleft(val)
print("Deque:",d)
x=d.pop()
print("deleted element:",x)
print("deque:",d)
y=d.popleft()
print("deleted element:",y)
print("deque :",d)'''


#extend and extendleft
'''from collections import deque
d=deque (map(int,input("enter elements:").split()))
x=list(map(int,input("enter elements :").split()))
d.extend(x)
print("deque:",d)
y=list(map(int,input("enter elements").split()))
d.extendleft(y)
print("deque :",d)'''


#remove and reverse
'''from collections import deque
d=deque(map(int,input("enter elememts").split()))
val=int(input("enter value to remove:"))
print("Deque :",d)
d.remove(val)
print("deque :",d)
d.reverse()
print("reversed deque :",d)'''


#rotate and rotateleft
'''from collections import deque
d=deque (map(int,input("enter elements").split()))
r=int(input("enter value to rotations:"))
print("deque :",d)
d.rotate(r)
print("deqye:",d)
r=int(input("enter value to rotations:"))
d.rotate(-r)
print("deque :",d)'''


#index, insert ,copy and clear
from collections import deque
d=deque(map(int,input("enter elements").split()))
print("deque :",d)
x=int(input("enter value to serach index:"))
print("index:",d.index(x))
pos=int(input("enter position :"))
y=int(input("enter value:"))
d.insert(pos,y)
print("deque:",d)
c=d.copy()
print("duplicate deque:",c)
d.clear()
print("deque :",d)


    












        
