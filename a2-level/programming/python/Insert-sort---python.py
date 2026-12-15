# Saved from CS with ZAK · https://cswithzak.com/tools/python-runner

# insert sort - Python
import random as r
def insertSort(arr):
    for i in range(1,len(arr)):
        key = arr[i]
        j = i -1
        while (j >= 0) and (arr[j] > key):
            arr[j+1] = arr[j]
            j -= 1 # j = j -1
        arr[j+1] = key

x = [r.randint(1,50) for _ in range(10)]
print('Unsorted:', x)
insertSort(x)
print('Sorted:',x)
