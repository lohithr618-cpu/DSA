#1. Two pointer approches

#double ended  - two pointer approch - reverse an array
'''arr= list(map(int,input("enter values:").split()))
left= 0
right =len(arr)-1
while left <right:
    arr[left],arr[right] = arr[right],arr[left]
    left+=1
    right-=1
    print(arr)'''

#reverse string
'''text=input("enter string:")
arr=list(text)
left=0
right=len(arr)-1
while left <right:
    arr[left],arr[right]=arr[right],arr[left]
    left+=1
    right-=1
result=''
for ch in arr:
    result+=ch
print(result)'''

#2 value sum
'''arr= list(map(int,input("enter values:").split()))
target=int(input("enter target:"))
left=0
right=len(arr)-1
while left<right:
    if target ==arr[left]+arr[right]:
        print("pair found :",arr[left],arr[right])
        left+=1
    else:
        right-=1'''
    
