
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    def display(self):
        current = self.head

        while current is not None:
            print(current.data, end=" -> ")
            current = current.next

        print("None")


# Creating nodes
ll = LinkedList()

n1 = Node(10)
n2 = Node(20)
n3 = Node(30)

# Connecting nodes
ll.head = n1
n1.next = n2
n2.next = n3

# Display
ll.display()



# class LinkedList:
#     def __init__(self):
#         self.head = None

#     def display(self):
#         current = self.head

#         while current is not None:
#             print(current.data, end=" -> ")
#             current = current.next

#         print("None")