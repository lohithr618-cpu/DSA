#implementation of stack(expression)
'''
1.prefix
2.postfix
3.infix
4.prefix-postfix
5.viceversa
'''

#prefix
'''exp=input("enter a expression:")
stack=[]
result=""
exp=exp[::-1]
for ch in exp:
    if ch.isalnum():
        result+=ch
    else:
        while stack and (ch in '+-' and stack[-1] in '*/^' )or (ch in '*/' and stack[-1]=='^'):
            result+=stack.pop()
        stack.append(ch)
while stack:
    result+=stack.pop()
print("prefix:",result[::-1])'''


'''exp=input("enter a expression:")
stack=[]
result=""
def priority(op):
    if op=='^':
        return 3
    elif op in '*/':
        return 2
    elif op in '+-':
        return 1
    return 0
exp=exp[::-1]
for ch in exp:
    if ch.isalnum():
        result+=ch
    else:
        while stack and priority (stack[-1])>=priority(ch):
            result+=stack.pop()
        stack.append(ch)
while stack:
    result+=stack.pop()
print("prefix:",result[::-1])'''



#Postfix Stack:
'''
exp=input('enter the expression: ')
stack=[]
result=""
def priority(op):
    if op=="^":
        return 3
    elif op in '*/':
        return 2
    elif op in '+-':
        return 1
    return 0
for i in exp:
    if i.isalnum():
        result+=i
    else:
        while stack and priority(stack[-1])>=priority(i):
            result+=stack.pop()
        stack.append(i)
while stack:
    result+=stack.pop()

print('postfix:',result)
'''
#Prefix to Postfix:
exp=input('enter the expression:')
stack=[]
for ch in exp[::-1]:
    if ch.isalnum():
        stack.append(ch)
    else:
        a=stack.pop()
        b=stack.pop()
        stack.append(a+b+ch)
print('Postfix:',stack[-1])

