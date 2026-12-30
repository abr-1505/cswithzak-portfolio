# Saved from CS with ZAK · https://cswithzak.com/tools/python-runner

 
total=0
avg=0
mylist=[0]*5
# By that I created five empty spaces, populated by an initial integer value zero, I could've also written myList = [ "","","","","",""] and same with 0s repeated 5 times, but what is written in code is much cleaner
for index in range(5):
    mynum=int(input("Enter a number"))
    mylist[index]=mynum
    total=total+mynum 

avg=total/5
print("Total:",total)
print(f"Average: {avg:.1f}")
# see that 1f ? that's how I forced the avg value to round into one decimeal place!
