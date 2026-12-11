# Saved from CS with ZAK · https://cswithzak.com/tools/python-path/9618-p4

word=input("Enter a word, I shall spit out its palindrome")
word=word.lower()
index=len(word)-1
palindrome=True
j=0 
for i in range(index,-1,-1):
    newchar=word[i]
    if newchar==word[j]:
        j=j+1
    else:
        print("Not a palindrome")
        palindrome=False
        break 
if palindrome == True: 
    print("Palindrome")
    
    
# Another longer way to do this is to run a for loop from index = len(word)-1 to 0 with step -1 ... and declaring a counter vriable for word that will be j and compare, if all true then there you have it its a palindrome. else not. 

 # Another more efficient way:
#word=input("Enter a word, I shall spit out its palindrome")
#word=word.lower()
#newword = word[::-1]
#if newword==word:
 #   print("Palindrome")
#else:
 #   print("Not a palindrome")
