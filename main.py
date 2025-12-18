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

x = int(input("Give me a number in base 10 please?"))
base = int(input("What base do you want it to be converted to? (2-32)"))
bits = []
letters = ['A','B','C','D','E','F','G','H','I','J','K','L','M',
           'N','O','P','Q','R','S','T','U','V','W','X','Y','Z']

def convert(x,base):
    while x>0:
        rem = x % base
        for i in range(10,36):
            if rem == i:
                rem == letters[i]
                bits.append(rem)
            else:
                bits.append(rem)
        x = x // base
        final = ""
    for i in range(len(bits)):
        final = final + str(bits[-i - 1])
    print(final)

convert(x,base)



