st = []
n=3
str="759816283"
st.append(str[0])
res = " "

for i in range(1,len(str)):
    while n>0 and len(st)!=0 and ord(st[-1])-ord('0') >= ord(str[i])-ord('0'):
            st.pop()
            n-=1
    st.append(str[i])

for i in range(len(st)-1,-1,-1):
    res = st[i]+res 

print(res)


    
