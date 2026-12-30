# Saved from CS with ZAK · https://cswithzak.com/tools/python-path/9618-p4

myarray=[""]*6 
for index in range(6):
    myarray[index]=input() 
    

flag = False
x=input("Enter a name to search")
for index in range(6):
    if myarray[index]==x:
        flag=True
        print(f"Found at index {index}")
        break
if flag == False:
    print("Not found")
