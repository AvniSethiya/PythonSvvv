#example of sliding window
lst = eval(input("Seats : "))
count, max = 0, 0
for seat in lst:
    if seat == 0:       # 0 = empty seats
        count+=1             # 1 = booked seats
    else:
        if max < count:
            max = count
        count = 0
if count > max:
    max = count

print(max)
       
        
        

