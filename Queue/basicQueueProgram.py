class Node:
    data = 0
    next = None
    def __init__(self,val):
        self.data = val

class Queue:
    que = None
    size = 0
    front = None
    rear = None


# to insert elements in  Queue
    def enqueue(self, val):   
        newnode = Node(val)
        if self.rear == None:
            self.rear = newnode
            self.front = newnode
            self.size +=1
            return
        self.rear.next = newnode
        self.rear = newnode
        self.size +=1


# to delete element from Queue
    def dequeue(self):
        if self.front==None:
            return -1
        val = self.front.data
        self.front = self.front.next
        self.size -=1
        return val
    
    def peek(self):
        if self.front == None:
            return -1
        return self.front.data
    
# contain operation
    def contains(self,key):
        if self.front == None:
            return False
        temp = self.front
        while temp!=None:
            if temp.data == key:
                return True
            temp = temp.next
        return False
    
# reverse operation
    def reverse(self):
        self.rear = self.front
        prev = None
        curr = self.front
        while curr!=None:
            agla = curr.next
            curr.next = prev
            prev = curr
            curr = agla

        self.front = prev

    def display(self):
        if self.front == None:
            return
        temp = self.front
        while temp!=None:
            print(temp.data,end=" ")
            temp = temp.next

#Implement stack using two queue                  
class Stack:
   
    def push(self,que,ele):
        que.enqueue(ele)

    def pop (self,que):
       temp = que.front 
       while temp.next.next != None:
           
           temp = temp.next
       val = temp.next.data
       temp.next = None
       que.rear = None
       return val

    def display (self,que):
        if que.front == None:
            return
        temp= que.front
        s=""
        while temp != None:
            s = str(temp.data) + " " +s
            temp = temp.next
        print(s)

if __name__=="__main__":
    # que = Queue()
    # que.enqueue(10)
    # que.enqueue(20)
    # que.enqueue(30)
    # que.enqueue(40)
    # que.enqueue(50)
    # que.enqueue(60)
    # que.enqueue(70)
    # que.enqueue(80)
    # que.display()
    # print()
    # que.dequeue()
    # que.display()
    # print()
    # print(que.peek())
    # print()
    # que.reverse()
    # que.display()

    # print()
    # que.dequeue()
    # que.display()

    # print()
    # que.enqueue(90)
    # que.display()
    st = Stack()
    que = Queue()
    st.push(20)
    st.push(10)
    st.push(30)
    # que.push(40)
    # que.push(50)
    # que.push(60)
    # que.push(70)
    # que.push(80)
    que.display()




























