#This is an example that uses XOR to check signs
#Example from Ms. E on Codingal

f = int(input("Number 1"))
g = int(input("NUmber 2"))
result = f^g

print("XOR result:", result)
if result < 0:
    print("The signs of both numbers differ ")

else:
    print("The signs of both numbers are the same! ")




#This simulator is an alternative method of comparing two intgers to see if they have the same sign. 
#Made by SubwayFan

print("Compare any two numbers of your choice.")
b = int(input("What's the first number? "))
d = int(input("What's the second number? "))

if (b == 0 and d == 0):
    print("Both numbers have the same sign!")
else:


    if (((b < 0) and (d < 0)) or (b >= 0) and (d >= 0)):
        print("Both have the same sign!")


    elif ((b == 0 and d < 0) or (d == 0 and b < 0)):
        print("The signs are different.")


    else:
        print("The signs are different.")