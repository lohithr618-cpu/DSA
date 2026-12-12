#greedy approach - activity selection
'''n=int(input("enter no of activities:"))
act=[]
for i in range(n):
    start,end=map(int,input("start time -end time").split())
    act.append((start,end))
act.sort(key=lambda x:x[1])
selected=[]
last_end=0
for start,end in act :
    if start >=last_end:
        selected.append((start,end))
        last_end=end
print("selected activities:")
for activity in selected:
    print(activity)
print("approved activity :",len(selected))'''

#coin exchange
coins=list(map(int,input("enter coin denomination:").split()))
amount=int(input("enter amount:"))
coins.sort(reverse=True)
count=0
selected=[]
for coin in coins:
    if amount>=coin:
        n=amount//coin
        count+=n
        amount%=coin
        selected.append((coin,n))
print("coins selected:")
for coin,n in selected:
    print(coin,"x",n)
if amount==0:
    print("minimum number of coins:",count)
else:
    print("exact amount cannot be forwarded:")

