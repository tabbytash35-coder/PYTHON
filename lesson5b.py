# functions with parameters 
# example 1 
def greeting(name):
    print("Hello",name)
# call the function 
greeting("Tabby")

# example 2
def addition(num1,num2):
    answer=num1+num2
    print("sum is",answer)
# call the function 
addition(20,30)
# NB:A Function is the reusable block of code that does a specific work 

addition(150,900)
 
addition(800,3200)

addition(-1500,-40)

# assignment 
# interest
def interest(principle,rate,time):
    answer=principle*rate/100*time
    print('simple interest is',answer)
# call the function 
interest(4000,10,4)

# bmi
def BMI(num1,num2):
    answer=num2/num1
    print("the bmi is",answer)
# call the function
BMI (20,100)  

# AREA
def area(num1,num2):
    answer=1/2*num1*num2
    print("area of triangle",answer)
# call the function 
area(4,6)    