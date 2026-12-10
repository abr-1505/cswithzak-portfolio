# Saved from CS with ZAK · https://cswithzak.com/tools/python-runner

# *Insert Sort - Python* 
import random as zak  # THis is random 
def insertSort(arr): 
     for i in range(1, len(arr)):
         key = arr[i]
         j = i -1 
         while (j>=0) and (arr[j]>key):  
             arr[j+1] = arr[j]
             j=j-1   # or j -=1              
         arr[j+1] =key 

# x = []  : Iniitilases Empty array

x = [zak.randint(1,50) for z in range(10) ] 
print('Unsorted: ',x )
insertSort(x) 
print ( 'Sorted: ',x)          

# worth 26 marks  
# Unsorted:  [7, 5, 50, 34, 46, 43, 26, 24, 15, 17]
# Sorted:  [5, 7, 15, 17, 24, 26, 34, 43, 46, 50]
