#str = ([[{}]])
# Balance parenthesis problem
str = "([[{([({})])}]])"
pairs = {
        ')': '(',
        ']': '[',
        '}': '{'
    }
st = []
for ch in str:
    if ch in "([{":
        st.append(ch)
        curr = str[ch]

    
