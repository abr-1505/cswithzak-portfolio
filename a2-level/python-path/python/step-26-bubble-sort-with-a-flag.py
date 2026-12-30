# Saved from CS with ZAK · https://cswithzak.com/tools/python-path/9618-p4

numm = int(input("Enter how many integers you want to sort"))
mylist=[0]*numm 
for index in range(numm):
    Num=int(input("Enter Number" ))
    mylist[index]=Num

def BubbleSort(mylist):
    for i in range(numm-1):
        swapped=False
        for j in range(numm-i-1):
            if mylist[j]>mylist[j+1]:
                mylist[j],mylist[j+1]=mylist[j+1],mylist[j]
                swapped=True
        if swapped ==False:
             break
    return mylist 
mylist=BubbleSort(mylist)
for index in range(len(mylist)):
    print(mylist[index],end=" ")
