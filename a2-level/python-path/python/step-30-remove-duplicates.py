# Saved from CS with ZAK · https://cswithzak.com/tools/python-path/9618-p4

n=int(input("Enter how many integer you want to enter"))
mylist=[0]*n 
val=0
j=0

seen=[]
for count in range(n):
    val=int(input())
    mylist[count]=val 
     
for count in range(n):
    if mylist[count] not in seen:
        val = mylist[count]
        print(val,end=" ")
    seen.append(val)
