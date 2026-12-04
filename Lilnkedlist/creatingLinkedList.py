
class Node:
    def __init__(self,data):
        self.data =data
        self.next = None

node_1= Node(10)
node_2 = Node(20)
node_3 = Node(30)

# connecting all the nodes 

node_1.next = node_2
node_2.next = node_3
node_3.next = None

# printing the linked list 

current = node_1
while current is not None:
    print(current.data,end=" -> ")
    current = current.next
print(None)