#deleteattail
class Node:
    data=0
    next=None

    def __init__(self,d):
        self.data=d

class Solution:
    def createnode(self,d):
        newnode=Node(d)
        return newnode
    def addathead(self,head,d):
        newnode=self.createnode(d)
        if head==None:
            head=newnode
            return head
        newnode.next=head
        head=newnode
        return head
    def addattail(self,head,d):
        newnode=self.createnode(d)
        if head==None:
            head=newnode
            return head
        temp=head
        while temp.next!=None:
            temp=temp.next
        
        temp.next=newnode
        return head
    
    def addatN(self,head,d,n):
        newnode=self.createnode(d)
        if head==None:
            head=newnode
            return head
        temp=head
        if n==1:
            head=self.addathead(head,d)
            return head
        for i in range(n-2):
            temp=temp.next
        newnode.next=temp.next
        temp.next=newnode
        return head
    def printlist(self,head):
        if head==None:
            print("List is empty.")
            return
        temp=head
        while temp!=None:
            print(temp.data,"->",end=" ")
            temp=temp.next

    def deleteattail(self,head):
        if head==None:
            return
        if head.next==None:
            return None
        temp=head
        while temp.next.next!=None:
            temp=temp.next
        temp.next=None
        return head

if __name__=="__main__":
    s=Solution()
    head=s.createnode(10)
    head=s.addathead(head,5)
    head=s.addathead(head,1)
    head=s.addattail(head,20)
    head=s.addattail(head,30) #1 5 10 20 30
    head=s.addatN(head,25,5)

    s.printlist(head)