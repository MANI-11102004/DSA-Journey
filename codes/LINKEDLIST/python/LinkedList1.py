class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
def print_linked_list(head):
    current = head
    while current:
        print(current.data, end=" -> ")
        current = current.next
    print("None")
def length_of_linked_list(head):
    current = head
    length = 0
    while current:
        length += 1
        current = current.next
    return length
node1 = Node(10)
node2 = Node(20)
node3 = Node(30)
node4 = Node(40)
node1.next = node2
node2.next = node3
node3.next = node4
print_linked_list(node1)
print("Length of linked list:", length_of_linked_list(node1))
print(node1)
print(node1.data)
print(node1.next)