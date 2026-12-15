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
#Goal: Sorts a list in-place by building a sorted left portion one item at a time
x = [r.randint(1,50) for _ in range(10)]
print('Unsorted:', x)
insertSort(x)
print('Sorted:',x)
# Goal: Sorts a list in-place by building a sorted left portion one item at a time
#Outer Loop (i): Picks each unsorted element (key = arr[i]) starting from index 1.
# Inner Loop (j): Compares key backwards against sorted elements on its left.
# Shift: Moves any element larger than key one spot to the right (arr[j + 1] = arr[j]). 
# Insert: Drops key into the empty gap (arr[j + 1] = key) once a smaller element or the start is reached. \
#Speed: Fast on nearly sorted lists (O(n)), slow on reverse-sorted lists (O(n^2)).
