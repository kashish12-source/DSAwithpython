    class Node:
        def __init__(self,data):
            self.data =data
            self.next = None 

    node1 = Node(10)
    node2 = Node(20)
    node3 = Node(40)
    node4 = Node(50)

    n5 = Node(15)
    n6 = Node(18)
    n7 = Node(70)

    node1.next = node2
    node2.next = node3
    node3.next = node4
    node4.next = None

    n5.next = n6
    n6.next = n7
    n7.next = None

    head1 = node1
    head2 = n5

    def merging(head1,head2):
        arr = []
        while head1 is not None:
            arr.append(head1.data)
            head1 = head1.next
        while head2 is not None:
            arr.append(head2.data)
            head2 = head2.next
        
        arr.sort()
        dummy = Node(-1)
        curr = dummy

        for  i in arr:
            curr.next = Node(i)
            curr = curr.next
        return dummy.next

    head = merging(head1,head2)
    while head is not None:
        print(head.data , end = " -> ")
        head = head.next 
    print(None)
            