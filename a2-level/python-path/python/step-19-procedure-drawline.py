# Saved from CS with ZAK · https://cswithzak.com/tools/python-path/9618-p4

def DrawLine(Length,Symbol):
    myline=""
    for index in range(1,Length+1):
        myline=myline + Symbol
    return myline      
         
Length=int(input("Enter a number: "))
Symbol=input("Enter symbol")
print( DrawLine(Length,Symbol) )
print (DrawLine(2*Length,Symbol))
