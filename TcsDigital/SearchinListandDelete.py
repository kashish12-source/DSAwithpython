# In this question you have to search the element in the list and if the element is found then deleted that element and then print the remainging list from the linkedlist 

class Node:
    def __init__(self,data):
        self.data = data 
        self.next = None

    
n1 = Node (10)
n2 = Node(20)
n3 = Node(30)
n4 = Node(40)
n5 = Node (50)

# creating a linked list 
n1.next = n2 
n2.next = n3
n3.next = n4
n4.next = n5 
n5.next = None

curr = n1 
print("Here is all the elements of the list ")

while curr is not None :
    print(curr.data,end = " -> ")
    curr = curr.next 
print(None )

print("Select the element you want to delete from the list ")
choice = int(input("Enter the element here : "))

if n1 is not None and n1.data == choice:
    n1 = n1.next
    print("Element deleted successfully")

else:
    curr = n1

    # Case 2: Deleting any other node
    while curr is not None and curr.next is not None:

        if curr.next.data == choice:
            curr.next = curr.next.next
            print("Element deleted successfully")
            break

        curr = curr.next

    else:
        print("Element not found")



curr = n1
while curr is not None :
    print(curr.data,end = " -> ")
    curr = curr.next 
print(None )