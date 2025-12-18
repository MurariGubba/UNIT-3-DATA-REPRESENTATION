"""decimal = int(input("Give a number in base 10 please?"))
bits = []
final = ""
while decimal > 0:
    remainder = decimal % 2
    bits.append(remainder)
    decimal = decimal // 2
for i in range(len(bits)):
    final = final + str(bits[-i-1])
print(final)""" #Code for normal to binary
'''list=[]
for i in range(10,33):
    list.append(i)

print(list)
print(range(10,32))'''
print("Welcome to the Number Base Converter!")  # Displays a welcome message
print("We can help convert numbers in base 10 to any base between 2 an 36.")  # Explains the program’s purpose
option = str(input("Would you go from base 10 or to base 10? (To, From)"))  # Asks user for conversion direction
input_number = input("Give me a number in that base please? ")  # Gets the number to be converted (string for letters)
base = int(input("What base is it from or to be converted to? "))  # Gets the base and converts it to an integer
letters = ['A','B','C','D','E','F','G','H','I','J','K','L','M',  # Letters used for bases > 10
           'N','O','P','Q','R','S','T','U','V','W','X','Y','Z']
def convert(input_number, base):  # Converts a base-10 number to another base
    bits = []  # Stores converted digits
    if input_number == 0:  # Special case for zero
        bits.append('0')
    while input_number > 0:  # Repeatedly divide until number becomes 0
        rem = input_number % base  # Finds remainder for current digit
        if rem < 10:  # If remainder is 0–9
            bits.append(str(rem))  # Append digit
        else:  # If remainder is 10 or higher
            bits.append(letters[rem - 10])  # Convert to corresponding letter
        input_number = input_number // base  # Integer division to reduce the number
    final = "".join(bits[::-1])  # Reverse digits and combine into a string
    print(final)  # Output the converted number

def base_to_decimal(input_number, base):  # Converts a number from any base to base 10
    input_number = str(input_number)  # Ensures the input is treated as a string
    input_number = input_number.upper()  # Converts letters to uppercase
    decimal = 0  # Stores the final base-10 value
    power = len(input_number) - 1  # Sets the starting exponent
    for i in input_number:  # Loops through each digit/letter
        if i.isdigit():  # If the character is a number
            value = int(i)  # Convert it to an integer
        else:  # If the character is a letter
            value = letters.index(i) + 10  # Convert letter to numeric value
        if value >= base:  # Checks if digit is valid for the base
            raise ValueError(f"Digit {i} is invalid for base {base}")  # Throws an error
        decimal += value * (base ** power)  # Adds digit’s value to total
        power -= 1  # Decreases power for next digit
    print(decimal)  # Outputs the decimal number
if option == "To":  # If user chose to convert TO base 10
    base_to_decimal(input_number, base)  # Call base-to-decimal function
else:  # Otherwise
    convert(input_number, base)  # Convert from base 10 to another base


