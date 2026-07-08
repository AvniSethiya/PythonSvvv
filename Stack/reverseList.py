"""Q. list=5,7,1,2,10,9, you need to find the next greatest element for each element in an array.
5->7, 7->10, 1->2, 2->10, 10->(-1), 9->(-1)"""

lst=[5,7,1,2,10,9]
#[7,10,2,10,-1,-1]
ans=[]
st=[]
for i in range(len(lst)-1,-1,-1):
    while(len(st)!=0):
        curr=lst[i]
        if curr<st[-1]:
            ans.append(st[-1])
            st.append(curr)
            break
        st.pop()
    if len(st)==0:
        ans.append(-1)
        st.append(lst[i])

ans.reverse()
print(ans)