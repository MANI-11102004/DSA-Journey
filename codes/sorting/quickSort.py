def partition(arr , low , high):
    pivot = arr[high]
    i = low
    for j in range(low , high):
        if arr[j] < pivot:
            arr[i] , arr[j] = arr[j] , arr[i]
            i += 1
    arr[i] , arr[high] = arr[high] , arr[i]
    return i
def quicksort(arr,low ,high):
    if low>=high:
        return
    pivotIndex = partition(arr , low , high)
    quicksort(arr , low , pivotIndex-1)
    quicksort(arr , pivotIndex+1 , high)
arr = [9,4,5,3,6,2,6,2,1]
print("Befor Sorting: ", arr)
quicksort(arr , 0 , len(arr)-1)
print("After Sorting: " , arr)