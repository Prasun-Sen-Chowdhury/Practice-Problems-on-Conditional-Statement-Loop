#Conditional Statement
#Largest among Three Numbers: Write a Python program that takes three numbers as input and prints out the largest among them.

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))

if a > b and a > c:
    print(a)
elif b > a and b > c:
    print(b)
else:
    print("Largest Number: ", c)


#Quadrant Identifier: Write a Python program that takes the coordinates (x, y) of a point as input and prints out which quadrant it belongs to (1st, 2nd, 3rd, or 4th).

x=int(input("Enter value (x): "))
y=int(input("Enter value (y): "))
if x > 0:
    if y > 0:
        print("1st Quadrant")
    else:
        print("4th Quadrant")
else:
    if y > 0:
        print("2nd Quadrant")
    else:
        print("3rd Quadrant")

#Age Classifier: Write a Python program that takes a person's age as input and prints out whether they are an 
#infant (0-1), toddler (2-3), child (4-12), teenager (13-19), adult (20+)
age=int(input("Enter age: "))
if age>=20:
    print ("Adult")
elif age>=13:
    print ("Teenager")
elif age>=4:
    print ("Child")
elif age>=2:
    print ("Toddler")
else:
    print ("Infant")

#BMI Calculator: Write a Python program that takes a person's height (in meters) and weight (in kilograms) as input and calculates their Body Mass Index (BMI). Print out their BMI and a message indicating whether they are
# underweight (<18.5), normal (18.5-24.9), overweight (25-29.9), or obese (>=30)
weight=float(input("Enter weight (in KG):  "))
height=float(input("Enter height (in Metre): "))
BMI=(weight/height**2)
print("Calculated BMI Value:", BMI)

if BMI>=30:
    print ("Obese")
elif BMI>=25:
    print("Overweight")
elif BMI>=18.5:
    print("Normal")
else:
    print("underweight")

#Temperature Converter: Write a Python program that takes a temperature input in Celsius and converts it to Fahrenheit 
#if the temperature is above 0°C, or to Kelvin if the temperature is below 0°C.

Celsius=float(input("Enter Today's Temparature(in Celsius): "))
Fahrenheit=((9*Celsius)/5)+32
Kelvin=Celsius+273
if Celsius>=0:
    print ("Fahrenheit: ", Fahrenheit, "F")
else:
    print("Kelvin: ", Kelvin, "K")

#Simple Calculator: Input two numbers and an operator (+, -, *, /).
#Use if-elif to perform the operation and print the result. Handle division by zero using conditions.

a=float(input("Enter value of a: "))
b=float(input("Enter value of b: "))
operator = input("Enter operator (+, -, *, /): ")
if operator=="+":
    print(a+b)
elif operator=="-":
    print(a-b)
elif operator=="*":
    print(a*b)
elif operator=="/":
    if b==0:
        print ("Invalid Result")
    else:
        print (a/b)

#Loops
#FizzBuzz: Write a Python program that prints the numbers from 1 to 100. But for multiples of three, print "Fizz" instead of the number, and for the multiples of five, print "Buzz". For numbers that are multiples of both three and five, print "FizzBuzz" using a for loop.

for Num in range (1,101):
    if Num%3==0 and Num%5==0:
        print ("FizzBuzz")
    elif Num%3==0:
        print("Fizz")
    elif Num%5==0:
        print("Buzz")
    else:
        print(Num)

#Sum of Digits: Write a Python program that takes an integer input from the user and calculates the sum of its digits using a while loop.
num=7896
digitcount=0
while num>0:
    num//=10
    digitcount+=1
print(digitcount)

#Sum of Digit
num = int(input("Enter an integer: "))
total = 0
while num > 0:
    digit = num % 10
    total = total + digit
    num = num // 10
print("Sum of digits:", total)

#Fibonacci Sequence (for loop): Input N. Print the first N terms of the Fibonacci sequence.
N = int(input("Enter N: "))
a = 0
b = 1

for num in range(N):
    print(a, end=" ")
    a, b = b, a + b

#Password Retry System (while loop) : 
# Predefined password. Let user try until correct or after 3 failed attempts show "Account locked"

password = "python"
attempt = 0

while attempt < 3:
    user = input("Enter password: ")

    if user == password:
        print("Access Granted")
        break
    else:
        attempt += 1
        print("Incorrect Password")

#Guess the Number Game (while loop): Consider a random number between 1 and 10. Let user guess until correct. Give hints: “Too high” or “Too low”.
    
Number=10
while True:
 User = int(input("Enter a random number: "))
 if User==Number:
    print("Number Matched")
    break
 elif User<Number:
    print("Too Low")
 else:
    print("Too High")


#Number Reverser: Write a Python program that takes an integer input from the user and prints its reverse using a while loop.

num = int(input("Enter a number: "))

revnum = 0

while num > 0:
    digit = num % 10
    revnum = (revnum * 10) + digit
    num = num // 10

print("Reversed Number:", revnum)

#Armstrong Number Checker: Write a Python program that takes an integer input from the user and checks if it is an Armstrong number 
#(a number that is equal to the sum of its own digits raised to the power of the number of digits) using a for loop.
          

num = 6381
original = num

digitcount = 0

while num > 0:
    num //= 10
    digitcount += 1

print(digitcount)

temp = original
SumofDigit = 0

while temp > 0:
    LastDigit = temp % 10
    SumofDigit += LastDigit ** digitcount
    temp //= 10

if SumofDigit == original:
    print("Armstrong Number")
else:
    print("Not an Armstrong Number")




