# Saved from CS with ZAK · https://cswithzak.com/tools/python-path/9618-p4

mylist = [0]*6 
index=0
count=0
for count in range(6): # instead of 6, write len(mylist)
    value = int(input("Enter a goddamn value please!"))
    mylist[count]=value 
largest = mylist[0]    
    
for count in range(len(mylist)):
    if mylist[count] > largest:
        largest = mylist[count]
        index=count 
      
    
print(f"Largest {largest} at index {index}")
