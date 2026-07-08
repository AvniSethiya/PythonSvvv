"""A chocolate factory is packing chocolates into the packets. The chocolate packets here represent an array  of N number of integer values. The task is to find the empty packets(0) of chocolate and push it to the end of the conveyor belt(array).

Example 1 :

N=8 and arr = [4,5,0,1,9,0,5,0].

There are 3 empty packets in the given set. These 3 empty packets represented as O should be pushed towards the end of the array

Input :

8  – Value of N

[4,5,0,1,9,0,5,0] – Element of arr[O] to arr[N-1],While input each element is separated by newline

Output:

4 5 1 9 5 0 0 0"""

# n = int(input("N : "))
# arr = []
# for i in range (n):
#     arr.append(int(input("arr: ")))
# result = []
# for i in arr:
#     if i != 0:
#         result.append(i)

# zero = arr.count(0)
# for i in range(zero):
#     result.append(0)

# print(result)

"""Joseph is learning digital logic subject which will be for his next semester. He usually tries to solve unit assignment problems before the lecture. Today he got one tricky question. The problem statement is “A positive integer has been given as an input. Convert decimal value to binary representation. Toggle all bits of it after the most significant bit including the most significant bit. Print the positive integer value after toggling all bits”.

Constrains-

1<=N<=100

Example 1:

Input :

10  -> Integer

Output :

5    -> result- Integer

Explanation:

Binary representation of 10 is 1010. After toggling the bits(1010), will get 0101 which represents “5”. Hence output will print “5”."""


# n = 15
# binary = bin(n)[2:]
# print(binary)
# toggle = " "
# for i in binary:
#     if i == "0":
#         toggle += "1"
#     else:
#         toggle+='0'

# print(toggle)

"""Jack is always excited about sunday. It is favourite day, when he gets to play all day. And goes to cycling with his friends. 

So every time when the months starts he counts the number of sundays he will get to enjoy. Considering the month can start with any day, be it Sunday, Monday…. Or so on.

Count the number of Sunday jack will get within n number of days.

 Example 1:

Input 

mon-> input String denoting the start of the month.

13  -> input integer denoting the number of days from the start of the month.

Output :

2    -> number of days within 13 days.

Explanation:

The month start with mon(Monday). So the upcoming sunday will arrive in next 6 days. And then next Sunday in next 7 days and so on."""

# start = "mon"
# n = 21
# days = ["mon","tue","wed","thu","fri","sat","sun"]
# start_index = days.index(start)
# count=0
# for i in range(n):
#     current_index = (start_index + i)%7
#     if current_index ==0:
#         count+=1

# print(count)


"""Airport security officials have confiscated several item of the passengers at the security check point. All the items have been dumped into a huge box (array). Each item possesses a certain amount of risk[0,1,2]. Here, the risk severity of the items represent an array[] of N number of integer values. The task here is to sort the items based on their levels of risk in the array. The risk values range from 0 to 2.

Example :

Input :

7  -> Value of N

[1,0,2,0,1,0,2]-> Element of arr[0] to arr[N-1], while input each element is separated by new line.

Output :

0 0 0 1 1 2 2  -> Element after sorting based on risk severity 

Example 2:

input : 10  -> Value of N 

[2,1,0,2,1,0,0,1,2,0] -> Element of arr[0] to arr[N-1], while input each element is separated by a new line.

Output : 

0 0 0 0 1 1 1 2 2 2  ->Elements after sorting based on risk severity."""

# n = int(input())
# arr=[]
# for i in range(n):
#     arr.append(int(input()))
# count0 = 0
# count1 = 0
# count2 = 0

# for num in arr:
#     if num == 0:
#         count0 += 1
#     elif num == 1:
#         count1+=1
#     else:
#         count2+=1

# for i in range(count0):
#     print("0",end="")
# for i in range(count1):
#     print("1",end="")
# for i in range(count2):
#     print("2",end="")


"""Given an integer array Arr of size N the task is to find the count of elements whose value is greater than all of its prior elements.

Note : 1st element of the array should be considered in the count of the result.

For example,

Arr[]={7,4,8,2,9}

As 7 is the first element, it will consider in the result.

8 and 9 are also the elements that are greater than all of its previous elements.

Since total of  3 elements is present in the array that meets the condition.

Hence the output = 3."""

# n = int(input())
# arr=[]
# for i in range(n):
#     arr.append(int(input()))
# count = 1                  #first element always included
# max = arr[0]              #current maximum is first element of array

# for i in range(1,n):
#     if arr[i]>max:
#         count+=1
#         max = arr[i]

# print(count)


"""A supermarket maintains a pricing format for all its products. A value N is printed on each product. When the scanner reads the value N on the item, the product of all the digits in the value N is the price of the item. The task here is to design the software such that given the code of any item N the product (multiplication) of all the digits of value should be computed(price).

Example 1:

Input :

5244 -> Value of N

Output :
160 -> Price 

Explanation:

From the input above 

Product of the digits 5,2,4,4

5*2*4*4= 160

Hence, output is 160."""

# n= input()
# res=1
# for i in n:
#     res*=int(i)
# print(res)


"""A furnishing company is manufacturing a new collection of curtains. The curtains are of two colors aqua(a) and black (b). The curtains color is represented as a string(str) consisting of a’s and b’s of length N. Then, they are packed (substring) into L number of curtains in each box. The box with the maximum number of ‘aqua’ (a) color curtains is labeled. The task here is to find the number of ‘aqua’ color curtains in the labeled box.
Note :If ‘L’ is not a multiple of N, the remaining number of curtains should be considered as a substring too. In simple words, after dividing the curtains in sets of ‘L’, any curtains left will be another set(refer example 1)
Example 1:
Input :
bbbaaababa -> Value of str
3    -> Value of L
Output:
3   -> Maximum number of a’s
Explanation:
From the input given above.
Dividing the string into sets of 3 characters each 
Set 1: {b,b,b}
Set 2: {a,a,a}
Set 3: {b,a,b}
Set 4: {a} -> leftover characters also as taken as another set
Among all the sets, Set 2 has more number of a’s. The number of a’s in set 2 is 3.
Hence, the output is 3.
Constraints:
1<=L<=10
1<=N<=50
The input format for testing 
The candidate has to write the code to accept two inputs separated by a new line.
First input- Accept string that contains character a and b only
Second input- Accept value for N(Positive integer number)
The output  format for testing
The output should be a positive integer number of print the message(if any) given in the problem statement.(Check the output in Example 1, Example 2)."""

s = input("string: ")
L = int(input())
max = 0

for i in range(0,len(s),L):
    part = s[i:i+L]
    count = part.count('a')
    if count>max:
        max = count
print(max)