lst = eval(input("Input : "))
k = int(input("K : "))                    #example of sliding window
sum, max = 0, 0

for ele in range(k):
    sum += lst[ele]
if max < sum:
    max = sum
for i in range(k, len(lst)):
    sum -= lst[i-k]
    sum += lst[i]
    if sum > max:
        max = sum

print(max)   