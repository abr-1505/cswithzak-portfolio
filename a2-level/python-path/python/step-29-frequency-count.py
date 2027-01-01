# Saved from CS with ZAK · https://cswithzak.com/tools/python-path/9618-p4

mylist = [0] * 6
dicecount = -1

while dicecount != 0:
    dicecount = int(input("Enter a dice value (0 to stop): "))
    if 1 <= dicecount <= 6:
        mylist[dicecount - 1] = mylist[dicecount - 1] + 1

for index in range(len(mylist)):
    print(f"{index + 1}: {mylist[index]}")
