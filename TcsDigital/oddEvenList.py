 
# Output: 1 -> 3 -> 5 -> 7
# Explanation: There is no even number, so no modification is needed.

class Node:
    def __init__(self,data):
        self.data= data
        self.next = None
    

n1 = Node(17)
n2 = Node(15)
n3 = Node(8)
n4 = Node(9)
n5 = Node (2)
n6 = Node(4)
n7 = Node(6)

n1.next = n2
n2.next = n3
n3.next = n4
n4.next = n5 
n5.next = n6
n6.next = n7
n7.next  =None
even = []
odd = []

curr = n1
while curr !=None:
    if curr.data%2 ==0:
        even.append(curr.data)
    else:
        odd.append(curr.data)
    print(curr.data,end=" -> ")
    curr = curr.next 
print(None)
print(even)
print(odd)
tail = None
head = None
for i in even :
    new_node =Node(i)
    if head ==None:
        head = new_node
        tail = new_node 
    else:
        tail.next = new_node 
        tail  = new_node 
for i in odd :
    new_node = Node(i)
    if head == None:
        head = new_node 
        tail = new_node 
    else:
        tail.next = new_node 
        tail = new_node 

while head != None:
    print(head.data,end =" -> ")
    head = head.next 
print(None)