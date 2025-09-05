""" Write a program to accept two numbers from the user and perform division. If any exception occurs,
 print an error message or else print the result."""

a=int(input("Enter the first number: "))
b=int(input("Enter the second number: "))

try:
    c=a/b
    print(c)
except ZeroDivisionError:
    print("Zerodivision error occurs")
except ValueError:
    print("You enter wrong value.")


""" Write a program to accept a number from the user and check whether it’s prime or not.
 If user enters anything other than number, handle the exception and print an error message."""

def is_prime(num):
    for i in range(2,num//2):
        if num%i==0:
            return False
    return True

try:
    num=int(input("Enter a number: "))
    res=is_prime(num)
    print(f"The number {num} is prime=",res)
except ValueError:
    print("You enter wrong value.")

"""Write a program to accept the file name to be opened from the user, 
if file exist print the contents of the file in title case or else handle the exception and print an error message."""

try:
    filename=input("Enter the file name: ")
    with open(filename,'r') as file:
        text=file.read()
        print(text.title())
except FileNotFoundError:
    print("File not exist")


"""Declare a list with 10 integers and ask the
 user to enter an index. Check whether the number in that 
 index is positive or negative number. If any invalid index 
 is entered, handle the exception and print an error message."""

li=[1,23,-4,-41,3435,657,-85,436,77,-3]

try:
    f=int(input("Enter the index you want to check"))
    if li[f]<0:
        print("The number is negative")
    elif li[f]>0:
        print("The number is positive.")
    else:
        print("The number is 0.")
except ValueError:
    print("You enter the wrong value.")
except IndexError:
    print("Error: Invalid index. Please enter a number between 0 and 9.")


"""You had saved the items and their price details in a text file,
which you purchased yesterday from a nearby super market

You need to know:
1. How many items did you purchase?
2. How many items are free?
3. What is the total amount you had to pay?
4. What is the discount amount?
5. What is the final amount did you pay after discount?

Help yourself by writing a python code to do this. Include necessary code
to handle the possible exceptions."""

try:
    filename = input("Enter the filename: ")
    
    with open(filename, 'r') as file:
        lines = file.readlines()

    total_items = 0
    free_items = 0
    total_amount = 0
    discount = 0

    for line in lines:
        parts = line.strip().split()
        if len(parts) < 2:
            continue  # skip invalid lines

        item = " ".join(parts[:-1])
        price_str = parts[-1]

        total_items += 1

        try:
            if price_str.lower() == "free":
                free_items += 1
            else:
                price = float(price_str)

                if price < 0:
                    discount += abs(price)
                else:
                    total_amount += price

        except ValueError:
            print(f"Invalid price for item '{item}', skipping...")

    final_amount = total_amount - discount

    print("\n--- Purchase Summary ---")
    print("Total items purchased:", total_items)
    print("Free items:", free_items)
    print("Total amount before discount:", total_amount)
    print("Discount amount:", discount)
    print("Final amount paid:", final_amount)

except FileNotFoundError:
    print("Error: File not found. Please check the filename and try again.")
except Exception as e:
    print("An unexpected error occurred:", e)
