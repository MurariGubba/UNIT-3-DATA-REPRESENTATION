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
print("Welcome to the Number Base Converter!")
print("We can help convert numbers in base 10 to any base between 2 an 36.")
option = str(input("Would you go from base 10 or to base 10? (To, From)"))
x = (input("Give me a number in that base please? "))
base = int(input("What base is it from or to be converted to? "))

letters = ['A','B','C','D','E','F','G','H','I','J','K','L','M',
           'N','O','P','Q','R','S','T','U','V','W','X','Y','Z']

def convert(x, base):
    bits = []
    if x == 0:
        bits.append('0')
    while x > 0:
        rem = x % base
        if rem < 10:
            bits.append(str(rem))
        else:
            bits.append(letters[rem-10])
        x = x // base
    final = "".join(bits[::-1])
    print(final)

def base_to_decimal(x, base):
    x = str(x)
    x = x.upper()
    decimal = 0
    power = len(x) - 1

    for i in x:
        if i.isdigit():
            value = int(i)
        else:
            value = letters.index(i) + 10

        if value >= base:
            raise ValueError(f"Digit {i} is invalid for base {base}")

        decimal += value * (base ** power)
        power -= 1

    print(decimal)

if option == "To":
    base_to_decimal(x,base)
else:
    convert(x, base)

