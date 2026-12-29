arr=[10,20,30,40,50]
target=30
low=0
high=len(arr)-1

while low<=high:
    mid=(low+high)//2
    if arr[mid]==target:
        print("Target finded at ",mid+1)
        break
    elif target<=arr[mid]:
        high=mid-1
    else:
        low=mid+1