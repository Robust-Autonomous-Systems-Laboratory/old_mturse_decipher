import random
import csv

def generateCipher():
    cipher = list(range(1,27))
    cipher = cipher + cipher
    random.shuffle(cipher)
    return cipher

def generateOutput(input):
    output = ""
    alphabet = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']
    for char in input:
        converted = alphabet[char-1]
        output = output + converted
    return output

cont = True
filename = "code.csv"
file = open(filename, 'r')
code = []
reader = csv.reader(file)
for row in reader:
    code = code + row

while cont:
    cipher = generateCipher()
    decipher = []
    for char in code:
        index = int(char, 16)
        decipher.append(cipher[index])
    output = generateOutput(decipher)
    print(output)
    cont = False