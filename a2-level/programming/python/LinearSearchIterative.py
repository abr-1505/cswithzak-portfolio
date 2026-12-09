# Saved from CS with ZAK · https://cswithzak.com/tools/pseudocode-runner

# linear search
import random as r
def linearSearch(n):
    Count = 0
    Found = False  # Found and Count are local variables
    for Count in range(len(arr)):
        if arr[Count] == n:
            Found = True
            break
    if Found:
        return Count
    else:
        return -1

arr = [r.randint(1,50) for _ in range(15)]
print(arr)
SearchVal = int(input('Enter value to search: '))
i = linearSearch(SearchVal)
if i == -1:
    print(SearchVal, 'is not found.')
else:
    print(SearchVal, 'is found at:', i+1)
