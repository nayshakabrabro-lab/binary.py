# Python program to convert a number into binary

num = int(input("Enter a number: "))

binary = ""

while num > 0:
    remainder = num % 2
    binary = str(remainder) + binary
    num = num // 2

print("Binary form is:", binary)