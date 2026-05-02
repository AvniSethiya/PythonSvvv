s = input("Enter a string : ")

def palindrome(s):
    n =len(s)
    for i in range (0,(n-1)//2+1):
        if s[i]!=s[n-1-i]:
            print("Not palindrome...")
            return
    print("Palindrome string..")



#count the frequency of the string
def countFrequency(s):
    dict = {}
    count=0
    for i in s:
        if i in dict:
            dict[i]+=1
            count+=1
        else:
            dict[i]=1
    print(count)
    return dict
countFrequency(s)

def anagram(s1,s2):
    d1=countFrequency(s1)
    d2=countFrequency(s2)

    for i in d1:
        if i not in d2 or d1[i]!=d2[i]:
            return False
        else:
            d2.pop(i)

    if len(d2.keys())==0:
        return True
    else:
        return False

s1=input("enter a string :")
s2=input("enter a string :")
print(anagram(s1,s2))
palindrome(s)