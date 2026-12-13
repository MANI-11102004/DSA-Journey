def merge(arr , low , high , mid):
    left = [0] * (mid-low+1)
    right = [0]*(high-mid)
    for i in range(len(left)):
        left[i] = arr[low+i]
    for j in range(len(right)):
        right[j] = arr[mid+1+j]
    i = 0
    j = 0
    k = low
    while i<len(left) and j < len(right):
        if left[i] < right[j]:
            arr[k] = left[i]
            i+=1
        else:
            arr[k] = right[j]
            j+=1
        k+=1
    while i<len(left):
        arr[k] = left[i]
        k+=1
        i+=1
    while j<len(right):
        arr[k] = right[j]
        j+=1
        k+=1
def mergesort(arr , low , high):
    if low >= high:
        return
    mid = low + (high-low)//2
    mergesort(arr , low , mid)
    mergesort(arr , mid+1 , high)
    merge(arr , low , high , mid)
    
arr = [9,4,5,3,6,2,6,2,1]
print("Befor Sorting: ", arr)
mergesort(arr , 0 , len(arr)-1)
print("After Sorting: ", arr)