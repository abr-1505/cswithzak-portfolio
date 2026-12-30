# Saved from CS with ZAK · https://cswithzak.com/tools/python-path/9618-p4

def GetMark():
    value = int(input("Enter the marks"))
    while  value<0 or value >100:
        print("Invalid")
        value = int(input("Enter the marks"))
    return value 
m1 = GetMark()
m2= GetMark()
print(f"Total: {m1+m2}")
