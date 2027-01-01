# Saved from CS with ZAK · https://cswithzak.com/tools/python-path/9618-p4

# mylist= [ ['']*3, for _  in range(3) ] 
mylist= [[0]*3] * 3 # First 3 for the columns, times that by 3 and you make 3 rows, hence 9 slots. 
RowTotal =0
GrandTotal = 0
for row in range(3):
     for col in range(3):
         value = int(input("Enter number"))
         mylist[row][col]= value 
         RowTotal = RowTotal + value
         GrandTotal= GrandTotal + value 
     print(RowTotal)
     RowTotal =0    
print(f"Grand total: {GrandTotal}")
