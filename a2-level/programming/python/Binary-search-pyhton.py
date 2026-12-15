# Saved from CS with ZAK · https://cswithzak.com/tools/python-runner

 # Recursive binary search - Python
import random
def RecBSearch(arr, target, lb, ub):
    mid = (lb+ub) // 2
    if lb > ub: # base case 1
        return -1
    elif arr[mid] == target: # base case 2
        return mid
    elif target > arr[mid]:
        return RecBSearch(arr, target, mid+1, ub)
    else:
        return RecBSearch(arr, target, lb, mid-1)

x = sorted([random.randint(1, 25) for _ in range(10)])
print(x)
Value = int(input('Enter value to search: '))
RetVal = RecBSearch(x, Value, 0, 9)
if RetVal == -1:
    print(Value, 'is not found.')
else:
    print(Value, 'is found at location:', RetVal)
# end of program
