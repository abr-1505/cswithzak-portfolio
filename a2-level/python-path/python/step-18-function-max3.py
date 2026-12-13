# Saved from CS with ZAK · https://cswithzak.com/tools/python-path/9618-p4

def Max3(A,B,C):
    if A==B and  A ==C and C==B:
        return A # return any of the 3 
    elif A>B and  A>C: 
        return A
    elif B>A and B>C: 
        return B
    elif C>A and C>B:
        return C
A=int(input("Enter value 1"))
B = int(input("Enter value 2"))
C = int(input("Enter value 3"))
print(Max3(A,B,C))
