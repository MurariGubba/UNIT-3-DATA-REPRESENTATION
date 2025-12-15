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