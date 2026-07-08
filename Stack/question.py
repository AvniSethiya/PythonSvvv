#lst = [100,80,60,70,60,75,85]
#we need to find the smaller and equal element till that element
# example -- for 100 there is only 1 element that is equal or smaller its 100 itself
lst = [100,80,60,70,60,75,85]
ans = []
st=[]
count = 1
for i in range (0,len(lst)):
    curr = lst[i]
    temp = []
    while len(st)!=0:
        if curr >= st[-1]:
            count+=1
            temp.append(st.pop())
        else:
            break 
    ans.append(count)
    st.append(curr)
    temp.reverse()
    st.extend(temp)

print(ans)
