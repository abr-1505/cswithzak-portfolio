# Saved from CS with ZAK · https://cswithzak.com/tools/python-path/9618-p4

CallCount =0 
def Greet(Name):
    global CallCount
    CallCount= CallCount +1  
    print(f"Hello {Name}")

Num=int(input("How many times should I hello?"))
for index in range(0,Num):
    Name=input("Enter a name")
    Greet(Name)
print(f"Calls: {CallCount}")
