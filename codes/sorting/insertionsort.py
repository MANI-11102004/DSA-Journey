def insertionSort(arr):
    n = len(arr)
    for i in range(n-1):
        j = i+1
        while j>0:
            if arr[j]<arr[j-1]:
                arr[j] , arr[j-1] = arr[j-1] , arr[j]
                j = j-1
            else:
                break
arr = [9,4,5,3,6,2,6,2,1 , -1]
print("Befor Sorting: ", arr)
insertionSort(arr)
print("After Sorting: ", arr)