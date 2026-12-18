 
# Input : LinkedList = 7 ->8 ->4 ->3 ->2 , n = 1 
# Output : 7 ->8 ->4 ->3  
# Explanation:  Linked list after deleting the 1st node from last which is 2, is 7 ->8 ->4 ->3  
 
# Input : LinkedList = 7 ->8 ->4 ->3 ->2 , n = 1 
# Output : 7 ->8 ->4 ->3  
# Explanation:  Linked list after deleting the 1st node from last which is 2, is 7 ->8 ->4 ->3  
 
# Input : LinkedList = 7 ->8 ->4 ->3 ->2 , n = 1 
# Output : 7 ->8 ->4 ->3  
# Explanation:  Linked list after deleting the 1st node from last which is 2, is 7 ->8 ->4 ->3  


class Node :
    def __init__(self,data):
        self.data = data 
        self.next = None 
    
n1 = Node(10)
n2 = Node(20)
n3 = Node(30)
n4 = Node (40)
n5 = Node (50)

n1.next = n2 
n2.next = n3
n3.next = n4 
n4.next = n5 
n5.next = None
length_of_ll = 0
current = n1 
while current is not None:
    print(current.data,end=" -> ")
    length_of_ll+=1
    current = current.next

print(None)

print(f"The length of the linked list is : {length_of_ll}")

pos = int(input("Enter the position of the node you want to delete : "))
current = n1
if pos <= length_of_ll:
    if pos == 0: 
        current = current.next 
    else : 
        distance = length_of_ll - pos
        for i in range (pos- 1):
            current = current.next 

        current.next = current.next.next 
        current = n1

while current is not None:
    print(current.data ,end=" -> ")
    current = current.next 
print(None)



