import random
import string

numbers = string.digits
punctuations = string.punctuation
lowercases = string.ascii_lowercase
uppercases = string.ascii_uppercase
all_things = [numbers, punctuations, lowercases, uppercases]

password = ""

for j in range(4):
    for i in range(2):
        password += all_things[j][random.randint(0, len(all_things[j]) - 1)]
print(password)
password = list(password)
random.shuffle(password)
print(password)

new_password = ""
for j in password:
    new_password += j
print(new_password)