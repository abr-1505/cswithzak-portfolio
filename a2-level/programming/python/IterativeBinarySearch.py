# Saved from CS with ZAK · https://cswithzak.com/tools/pseudocode-runner

# Binary search - Iterative
import random as r
def BSearch(arr, target): # Since list is sorted, we can use binary search
    # In Linear search if you have n elements, you will have to check all n elements in the worst case. In Binary search, you can find the element in log2(n) time.
    lb = 0
    ub = len(arr) -1 # -1 because index starts from 0, and the last index is always 1 less than the length of the list.
    while lb <= ub:
        mid = (lb + ub ) // 2
        if arr[mid] == target:
            return mid
        elif target > arr[mid]:
            lb = mid +1 # because the target is greater than the mid value, we can ignore the left half of the list and search in the right half.
        else:
            ub = mid -1
    return -1

x = sorted([r.randint(1,25) for _ in range (10)]) # or make a bubble sort function to sort the list before searching
print(x)
SearchVal = int(input("Enter value to search: "))
RetVal = BSearch(x, SearchVal)
if RetVal == -1:
    print(SearchVal,'is not found.')
else:
    print(SearchVal,'is found at location:',RetVal)
# end of the program ( recommended to write it for exams )
