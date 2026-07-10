# Fizz Buzz
# Fizz Buzz is a common programming challenge that goes like this. Write a program that accepts an integer from the
# user. If the integer is divisible by 3, the program should print Fizz. If the integer is divisible by 5, the program
# should print Buzz. If the integer is divisible by 3 and 5, the program should print Fizz Buzz.
# Otherwise, the program should print the number the user entered.

number = int(input("Enter an integer: "))

if number % 3 == 0 and number % 5 == 0:
    print("Fizz Buzz")
elif number % 3 == 0:
    print("Fizz")
elif number % 5 == 0:
    print("Buzz")
else:
    print(number)
