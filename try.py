# class Node:
#     def __init__ (self,data):
#         self.data=data
#         self.next=None

# a=Node(10)
# b=Node(20)
# c=Node(30)

# head=a
# a.next=b
# b.next=c

# current=head
# while current!=None:
#     print(current.data,end="-->")
#     current=current.next
# print(None)

arr=[8,4,7,5,6]
# def bubble_sort(arr):
#     n=len(arr)
#     for i in range(n):
#         for j in range(n-1-i):
#             if arr[j]>=arr[j+1]:
#                 arr[j],arr[j+1]=arr[j+1],arr[j]
#     print(arr)

# bubble_sort(arr)


def quick_sort(arr):
    if len(arr)<=1:
        return arr
    
    pi=arr[0]
    left=[]
    right=[]
    for i in range(1,len(arr)):
        if arr[i]<pi:
            left.append(arr[i])
        else:
            right.append(arr[i])

    return quick_sort(left)+[pi]+quick_sort(right)
print(quick_sort(arr))

