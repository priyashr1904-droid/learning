#Write a program that prints "Fizz" for multiples of 3, "Buzz" for 5, "FizzBuzz" for both
#Create a simple menu using match/case
#Print a multiplication table using nested loops
#Count down from 10 to 1 using a while loop


num = int(input("Enter any number:"))
if (num % 3 == 0) and (num % 5 == 0):
    print("Fizzbuzz")
elif (num % 3 == 0):
    print("FIzz")
elif (num % 5 == 0):
    print("Buzz")
else:
    print(i) 

ch = int(input("enter your choice (1-3):"))

match ch :
    case 1 :
        print("hello")
    case 2:
        print("hiii")
    case 3:
        print("bye")        

for i in range (1,11):
    print(2*i)

i = 10
while (i>=1):
    print(i)
    i -= 1    