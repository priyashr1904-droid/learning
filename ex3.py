# Write a function that calculates the factorial of a number
# Create a function that checks if a number is prime
# Build a temperature converter function (Celsius ↔ Fahrenheit)
# Write a function that reverses a string

def factorial(n):
    fact = 1
    for i in range(1,n+1):
        fact = fact * i
    return fact
print(factorial(5))

def prime_or_not(n):
    if n <= 1:
        return False
    for i in range(2,n):
        if n%i == 0:
            return False
    return True
print(prime_or_not(5))

def cel_to_farh(c):
    return (c* 9/5)+ 32

print(cel_to_farh(34))


def farh_to_cel(f):
    return (f - 32 )*5/9

print(farh_to_cel(77))


def rev_str(s):
    return s[::-1]
print(rev_str("PRIYA"))


