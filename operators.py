#Python Operators
#Operators are used to perform operations on variables and values.
#In the example below, we use the + operator to add together two values:

print(10 + 50)
sum1 = 100 + 500     # 150 (100 + 50)
print(sum1)
sum2 = sum1 + 250    # 400 (150 + 250)
print(sum2)
sum3 = sum2 + sum2   # 800 (400 + 400)
print(sum3)

#1.Arithmetic operators 

# Addition
a = 5
b = 4
print(a+b)

#Subtraction
a = 5
b = 4
print(a - b)

#Multiplication
a = 5
b = 4
print(a*b)

#Division
a = 5
b = 4
print(a/b)

#Modulus
a = 5
b = 4
print(a%b)

#Exponentiation
a = 5
b = 4
print(a**b)

#Floor division
a = 5
b = 4
print(a//b)

##2.Assignment Operators

x = 5
print(x)

x = 5
x += 3
print(x)

x = 5
x -= 3
print(x)

x = 5
x *= 3
print(x)

x = 5
x /= 3
print(x)

x = 5
x%=3
print(x)

x = 5
x//=3
print(x)

x = 5
x **= 3
print(x)

x = 5
x &= 3
print(x)

x = 5
x |= 3
print(x)

x = 5
x ^= 3
print(x)

x = 5
x >>= 3
print(x)

x = 5
x <<= 3
print(x)

##3.Comparison Operators

#Equal
x = 5
y = 3
print(x == y)

#Not equal
x = 5
y = 3
print(x != y)

#Greater than
x = 5
y = 3
print(x > y)

#Less than
x = 5
y = 3
print(x < y)

#Greater than or equal to
x = 5
y = 3
print(x >= y)

#Less than or equal to
x = 5
y = 3
print(x <= y)


##4.Logical Operators

# and = Returns True if both statements are true
# OR = Returns True if one of the statements is true
# not = Reverse the result, returns False if the result is true

#Test if a number is greater than 0 and less than 10:
x = 8
print(x > 0 and x < 10)

#Test if a number is less than 5 or greater than 10:
x = 8
print(x < 5 or x > 10)

#Reverse the result with not:
x = 5
print(not(x > 3 and x < 10))


##5.Identity Operators

'''Identity operators are used to compare the objects, not if they are equal,but if they are actually the same object, 
with the same memory location:'''

#1.is - Returns True if both variables are the same object.
x = ["apple", "banana"]
y = ["apple", "banana"]
z = x
print(x is z)
print(x is y)
print(x == y)

#2.not in - Returns True if both variables are not the same object.
x = ["mango", "banana"]
y = ["apple", "guava"]
z = x
print(x is not z)
print(x is not y)
print(x != y)


##6.Membership Operators
#1.in =	Returns True if a sequence with the specified value is present in the object.
c = ["orange","grapes"]
print("grapes" in c)

#2.not in = Returns True if a sequence with the specified value is not present in the object.
c = ["orange","grapes"]
print("grapes" not in c)


##7.Bitwise Operators
#Bitwise operators are used to compare (binary) numbers:

#1.& AND= Sets each bit to 1 if both bits are 1
print(6 & 3)      # 6 = 0 1 1 0
                  # 3 = 0 0 1 1 
                # ans= 2 = 0 0 1 0
                
#2.| OR= Sets each bit to 1 if one of two bits is 1   
print(8|4)        # 8 = 1 0 0 0
                  # 4 = 0 1 0 0
                  # ans= 12 =1 1 0 0       
                  
#3.^ XOR= Sets each bit to 1 if only one of two bits is 1   
print(8^6)        # 8 = 1 0 0 0
                  # 6 = 0 1 1 0
                  #ans= 14 =1 1 1 0
                  
#4.~ NOT= Inverts all the bits
print(~3)    

#5.<< Zero fill left shift= Shift left by pushing zeros in from the right and let the leftmost bits fall off.
print(3 << 2)      #3 = 0 0 1 1       
                   #ans= 12 = 1 1 0 0
                   
#6. >> Signed right shift= Shift right by pushing copies of the leftmost bit in from the left, and let the rightmost bits fall.
print(8>>2)       #8 = 1 0 0 0
                  #ans= 0 0 1 0
                   













