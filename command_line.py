"""Through command line arguments three strings seperated by space are given to you.
Each string is a series of numbers seperated by hyphen(-). You like allnumbers in string 1 and dislike all
numbers in string 2.

Thrid string contains the numbers given to you. Your initial happiness is 0.
When you encounter a number which is present in string 1,add 1 to your happiness, if it is present in string 2,
add -1 to your happiness. Otherwise  your happiness does not change.
Output your final happiness at the end."""

import sys

def count_happiness(str1,str2,str3):
    l1=list(map(int,str1.split("-")))
    l2=list(map(int,str2.split("-")))
    l3=list(map(int,str3.split("-")))
    happiness=0
    for i in l3:
        if i in l1:
            happiness=happiness+1
        elif i in l2:
            happiness=happiness-1
    return happiness


s1 = sys.argv[1]
s2 = sys.argv[2]
s3 = sys.argv[3]
result = count_happiness(s1, s2, s3)
print("Happiness Score:", result)


# str1=input("Enter numbers seperated by hyphen: ")
# str2=input("Enter numbers seperated by hyphen: ")
# str3=input("Enter numbers seperated by hyphen: ")
# res=count_happiness()
# print(res)

"""Write a program to accept two numbers as command line arguments 
and display their sum."""

# def sum1(a,b):
#     return a+b

# a=int(sys.argv[1])
# b=int(sys.argv[2])
# print(sum1(a,b))

""" Write a program to accept a welcome message through command line
 arguments and display the file name along with the welcome message.
"""
# def wel_fun(str1):
#     return str1

# arg = sys.argv[1]
# filename = sys.argv[0]
# welcome_message = wel_fun(arg)
# print(f"The file name is: {filename}")
# print(f"Welcome: {welcome_message}")

""" Write a program to accept 10 numbers through command line
 arguments and calculate the sum of prime numbers among them."""

import sys

def is_prime(n):
    if n <= 1:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True


if len(sys.argv) != 11:
    print("Usage: python sum_primes.py num1 num2 num3 ... num10")
    sys.exit(1)

numbers = list(map(int, sys.argv[1:]))
prime_sum = sum(num for num in numbers if is_prime(num))
print("Sum of prime numbers:", prime_sum)


