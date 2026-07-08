lst = [5,7,1,2,10,9]
stack = []
result = []

for i in range(0, len(lst)):
        curr = lst[i]
        while len(stack) != 0 :
            if curr<stack[-1]:
                 result.append(stack[-1])
                 stack.append(curr)
                 break
            stack.pop()

        if len(stack) == 0:
            result.append(-1)
            stack.append(curr)
       
print(result)