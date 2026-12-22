arr=[8,1,5,7,2,3]
# def Bubble_Sort(arr):
#     n = len(arr)
#     for i in range(n):
#         for j in range(n - 1 - i):

#             if arr[j] > arr[j + 1]:
#                 arr[j], arr[j + 1] = arr[j + 1], arr[j]

#     return arr


# def Binary_Search(arr, key):
#     low = 0
#     high = len(arr) - 1
#     while low <= high:
#         mid = (low + high) // 2
#         if arr[mid] == key:
#             return mid
#         elif key < arr[mid]:
#             high = mid - 1

#         else:
#             low = mid + 1

#     return -1
# n = int(input("Enter number of elements: "))
# arr = []
# for i in range(n):
#     num = int(input("Enter element: "))
#     arr.append(num)


# print("Original Array:", arr)

# arr = Bubble_Sort(arr)

# print("Sorted Array:", arr)

# key = int(input("Enter element to search: "))

# result = Binary_Search(arr, key)

# if result != -1:
#     print("Element found at index:", result)
# else:
#     print("Element not found")

def bubble_sort():
    for i in range(len(arr)):
        for j in range(len(arr)-1-i):
            if arr[j]>arr[j+1]:
                arr[j],arr[j+1]=arr[j+1],arr[j]
    return arr
    
print(bubble_sort())
