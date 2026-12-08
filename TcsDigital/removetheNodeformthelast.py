 
# Input : LinkedList = 7 ->8 ->4 ->3 ->2 , n = 1 
# Output : 7 ->8 ->4 ->3  
# Explanation:  Linked list after deleting the 1st node from last which is 2, is 7 ->8 ->4 ->3  
 
# Input : LinkedList = 7 ->8 ->4 ->3 ->2 , n = 1 
# Output : 7 ->8 ->4 ->3  
# Explanation:  Linked list after deleting the 1st node from last which is 2, is 7 ->8 ->4 ->3  
 
# Input : LinkedList = 7 ->8 ->4 ->3 ->2 , n = 1 
# Output : 7 ->8 ->4 ->3  
# Explanation:  Linked list after deleting the 1st node from last which is 2, is 7 ->8 ->4 ->3  

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


n1 = Node(7)
n2 = Node(8)
n3 = Node(4)
n4 = Node(3)
n5 = Node(2)

n = 1

# Connecting nodes
n1.next = n2
n2.next = n3
n3.next = n4
n4.next = n5

# Step 1: Count total nodes
current = n1
count = 0

while current is not None:
    count += 1
    current = current.next

# Step 2: Calculate position
pos = count - n

# Step 3: Handle deletion of head
if pos == 0:
    n1 = n1.next

else:
    current = n1

    # Reach the node before the node to delete
    for i in range(pos - 1):
        current = current.next

    # Delete the node
    current.next = current.next.next

# Step 4: Print updated linked list
current = n1

while current is not None:
    print(current.data, end=" -> ")
    current = current.next

print("None")
