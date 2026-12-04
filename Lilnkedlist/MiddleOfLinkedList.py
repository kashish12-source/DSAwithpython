class Node:
    def __init__(self,data):
        self.data =data
        self.next =None

    
node1 = Node(10)
node2=Node(20)
node3 = Node(30)

node1.next = node2
node2.next = node3
node3.next =None

head = node1
count = 0
while head is not None : 
    count+=1
    head = head.next 
print(count)
mid = count//2
print(mid)
head = node1
count = 0
while head is not None:
    count+=1
    if count == mid+1:
        print(head.data)
        break
    head = head.next
