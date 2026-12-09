# Saved from CS with ZAK · https://cswithzak.com/tools/pseudocode-runner

# In Binary search since the data set in searching is halved ( decreased)) it is relative to, and can be implemented using recursion. The recursive function will call itself with a smaller data set until the target is found or the data set is empty.
import random as r
# Recursive Binary Search - Python
def BSearchRecursive(arr, target, lb, ub): 
    mid = (lb + ub) // 2
    if lb > ub:
        return -1 # base case 1 
   
    if arr[mid] == target:  # base case 2 
        return mid
    elif target > arr[mid]:  # if target is ahead of mid, we can ignore the left half of the list and search in the right half.
        return BSearchRecursive(arr, target, mid + 1, ub) # lb is updated to mid + 1 because we are ignoring the left half of the list and searching in the right half.
    
    else:
        return BSearchRecursive(arr, target, lb, mid - 1)  
    # two general cases are handled above, the last case is when the target is less than the mid value, we can ignore the right half of the list and search in the left half.

x = sorted([r.randint(1,25) for _ in range (10)]) # or make a bubble sort function to sort the list before searching
print(x)
SearchVal = int(input("Enter value to search: "))
RetVal = BSearchRecursive(x, SearchVal, 0, 9) 
# 0 is the lower bound and 9 is the upper bound of the list, since the list has 10 elements and the index starts from 0.
if RetVal == -1:
    print(SearchVal,'is not found.')
else:
    print(SearchVal,'is found at location:',RetVal)
    # end of program  ( worth 14 marks in exams,)
