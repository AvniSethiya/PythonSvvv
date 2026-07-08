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
