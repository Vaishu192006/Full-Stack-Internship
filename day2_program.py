#8. Basic Problem-Solving Programs

#8.1 Check Whether a Number Is Even or Odd:
num = int(input("Enter a number: "))
if num % 2 == 0:
    print("Even number")
else:
    print("Odd number")

#8.2 Find the Largest of Three Numbers:
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))

if a >= b and a >= c:
    print("Largest number is", a)
elif b >= a and b >= c:
    print("Largest number is", b)
else:
    print("Largest number is", c)

#8.3 Calculate Factorial:
num = int(input("Enter a number: "))
fact = 1
for i in range(1, num + 1):
    fact = fact * i
print("Factorial is", fact)


#8.4 Check Whether a Number Is Prime:
num = int(input("Enter a number: "))
count = 0
if num > 1:
    for i in range(1, num + 1):
        if num % i == 0:
            count += 1
if count == 2:
    print("Prime number")
else:
    print("Not a prime number")


#8.5 Reverse a Number
num = int(input("Enter a number: "))
rev = 0
while num > 0:
    digit = num % 10
    rev = rev * 10 + digit
    num = num // 10
print("Reversed number is", rev)


#8.6 Print Multiplication Table
num = int(input("Enter a number: "))
for i in range(1, 11):
    print(num, "x", i, "=", num * i)

