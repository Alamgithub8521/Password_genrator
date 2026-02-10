#Password generator Project

import random
print("🎈🎈🎈Welcome to Password Genrator!!🎈🎈🎈")

alphabets = [
    'a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 
    'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z',
    'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 
    'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z'
]

symbols = [
    '!', '"', '#', '$', '%', '&', "'", '(', ')', '*', '+', ',', '-', '.', '/', 
    ':', ';', '<', '=', '>', '?', '@', '[', '\\', ']', '^', '_', '`', '{', '|', '}', '~'
]

numbers=['0','1','2','3','4','5','6','7','8','9']

pass_list=[]
num=int(input("How many you want to Number in Your password: = "))
lett=int(input("How many you want to letter in Your password: = "))
symb=int(input("How maby you want to symbol in your pasword: = "))

for i in range(1,num+1):
    char = random.choice(numbers)
    pass_list += char
for i in range(1,lett+1):
    char = random.choice(alphabets)
    pass_list += char
for i in range(1,symb+1):
    char = random.choice(symbols)
    pass_list += char
random.shuffle(pass_list)

password = ""

for char in pass_list:
    password += char
print(f"Your is {password} ")

