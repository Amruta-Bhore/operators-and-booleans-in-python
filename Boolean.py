#1.Boolean Values
#In programming you often need to know if an expression is True or False.
#You can evaluate any expression in Python, and get one of two answers, True or False.
#When you compare two values, the expression is evaluated and Python returns the Boolean answer:

print(10 > 9)    #return true
print(10 == 9)   # return false
print(10 < 9)    #return false

#2.Print a message based on whether the condition is True or False:
a = 25
b = 33

if b > a:
  print("b is greater than a")
else:
  print("b is not greater than a")
  
#3.Print "YES!" if the function returns True, otherwise print "NO!":
def myFunction() :
  return True

if myFunction():
  print("YES!")
else:
  print("NO!")
  
#4.Inside the editor, complete the following steps:
print(10 > 9)

print(10 == 9)

print(bool("Hello"))

print(bool(0))