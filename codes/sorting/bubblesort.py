def bubbleSort(arr):
    n = len(arr)
    for i in range(n-1):
        swapped = False
        for j in range(n-1-i):
            if arr[j]>arr[j+1]:
                arr[j] , arr[j+1] = arr[j+1] , arr[j]
                swapped = True
        if swapped == False:
            break
            
arr = [9,4,5,3,6,2,6,2,1]
print("Befor Sorting: ", arr)
bubbleSort(arr)
print("After Sorting: ", arr)