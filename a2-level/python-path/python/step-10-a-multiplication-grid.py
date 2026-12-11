# Saved from CS with ZAK · https://cswithzak.com/tools/python-path/9618-p4

n=int(input("Enter a digit and I shall output its multiplication grid: "))
for row in range(1,n+1):
     for column in range (1,n+1):
         number = row * column
         print(number,end=" ")
     print()  # Move to the next line after each row
