'''
prefix sum
prefix sum range
2 4 6 8 10
2 6 12 20 30
'''

#prefix an array
'''arr= list (map(int,input("enter values:").split()))
prefix=[]
total=0
for i in range(len(arr)):
    total+=arr[i]
    prefix.append(total)
print("prefix sum:",prefix)'''

#prefix an array
'''arr=list(map(int,input("enter values:").split()))
prefix =[]
total=0
for i in range(len(arr)):
    total+=arr[i]
    prefix.append(total)
print("prefix sum:",prefix)
s=int(input("enter starting point:"))
e=int(input("enter ending point:"))
if s<0 or e>=len(arr) or s>e:
    print("invalid positions")
elif s==0:
    print("range sum",prefix[e])
else:
    print("range sum:",prefix[e]- prefix[s-1])'''

#prefix - count the no of subarrays
'''arr= list(map(int,input("enter values:").split()))
target = int(input("enter target:"))
count=0
for i in range(len(arr)):
    total=0
    for j in range(i,len(arr)):
        total+=arr[j]
        if total== target:
            count+=1
print("count:",count)'''

#prefix - count the number of subarray
'''arr= list(map(int,input("enter values:").split()))
target =int(input("enter target :"))
count=0
freq={0:1}
total=0
for i in range(len(arr)):
    total+=arr[i]
    if total- target in freq:
        count+=freq[total-target]
    freq[total]=freq.get(total,0)+1
print("count:",count)'''


          
