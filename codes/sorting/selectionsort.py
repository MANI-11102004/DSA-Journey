def selectionSort(arr):
    n = len(arr)
    for i in range(n):
        min_idx = i
        for j in range(i+1 , n):
            if arr[j]<arr[min_idx]:
                min_idx = j
        arr[i] , arr[min_idx] = arr[min_idx] , arr[i]

arr = [9,4,5,3,6,2,6,2,1]
print("Befor Sorting: ", arr)
selectionSort(arr)
print("After Sorting: ", arr)