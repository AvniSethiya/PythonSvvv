n=4
for i in range(1,n+1):
    for k in range(1, n-i+1):
        print(" ", end="")
    for j in range(1,i+1):
        print("*", end="")

    print()
print("---------------------------------------------------------------------------")
n=4
for i in range(1,n+1):
    for k in range(1, n-i+1):
        print(" ", end="")
    for j in range(1,i+1):
        print(" * ", end="")

    print()

print("---------------------------------------------------------------------------")

n=4
for i in range(n):
    for j in range (n-i):
        print(" ", end="")
    for k in range(2*i-1):
        print("*",end="")
    print()

print("---------------------------------------------------------------------------")

n=4
for i in range(n):
    for j in range (i):
        print(" ", end="")
    for k in range(2*(n-i)-1):
        print("*",end="")
    print()

print("---------------------------------------------------------------------------")

n=4
for i in range(1,2*n):
    if i <= n:
        for k in range (1,n-i+1):
            print(" ",end="")
        for j in range(1,2*i):
            print("*",end="")
    else:
        for k in range (1,i-n+1):
            print(" ",end="")
        for j in range(1,2*(2*n-i)):
            print("*",end="")
    print()

print("---------------------------------------------------------------------------")

n=5
for i in range(1,n+1):
    for k in range(1,i+1):
        print(" ",end="")
    for j in range (1, 2*i):
        print("*",end="")
    print()