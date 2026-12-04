from sys import _current_exceptions
class Node:
    def __init__(self,data):
        self.data = data
        self.next = None

node1 = Node(10)
node2 = Node(20)
node3 = Node(30)

# connecting nodes 

node1.next = node2
node2.next = node3
node3.next = None

def reverse_list(head):
    prev = None 
    current = head 

    while current is not None:
        next_node = current.next 
        current.next = prev
        prev = current 
        current = next_node 
    return prev

head = reverse_list(node1)
current = head 

while current is not None:
    print(current.data,end=" -> ")
    current= current.next
print(None)


    
