
def quick_sort(arr):

    if len(arr) <= 1:
        return arr

    pivot = arr[0]

    left = []
    right = []

    for i in range(1, len(arr)):

        if arr[i] < pivot:
            left.append(arr[i])
        else:
            right.append(arr[i])

    return quick_sort(left) + [pivot] + quick_sort(right)
arr=[4,6,2,5,7,9,1,3]
print(quick_sort(arr))


# n = int(input("Enter number of elements: "))

# arr = []

# for i in range(n):
#     num = int(input("Enter element: "))
#     arr.append(num)

# print("Original array:", arr)

# sorted_arr = quick_sort(arr)

# print("Sorted array:", sorted_arr)