# Saved from CS with ZAK · https://cswithzak.com/tools/python-path/9618-p4

prime = True
def is_prime(n,prime):
   
  if n <= 1:
    return False
  # Starts at n - 1 and steps by -1 down to 2
  for divisor in range(n - 1, 1, -1):
    if n % divisor == 0:
      prime = False
      break  # Stop early since we found a factor

  return prime

n=int(input("Enter Number"))
BoolVal=is_prime(n,prime)
if BoolVal == True:
    print("Prime")
else:
    print("Not prime")
