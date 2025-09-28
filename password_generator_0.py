import random

import string

def generate_pswrd(length):
    
    lowercase = string.ascii_lowercase

    uppercase = string.ascii_uppercase

    digits = string.digits

    punctuations = string.punctuation

    space = " "
    
    if length < 4:
        
        raise ValueError("Length of the password must be atleast 4")

    mandatory_charectors = random.choice(lowercase) + random.choice(uppercase) + random.choice(digits) + random.choice(punctuations)

    for i in range(length - 4):

        optional_charectors = random.choice(lowercase) + random.choice(uppercase) + random.choice(digits) + random.choice(punctuations) + space

        mandatory_charectors += optional_charectors

        password = random.shuffle(list(mandatory_charectors))

        return password

    

print('''Hey,what's up!
  Having problems with generating  passwords.
  If so let me try to help you.''')

length = int(input("Enter the length of the password you wish to create: "))

print(generate_pswrd(length))

print()

print("Save it cautiously for your future use. Thank you.")
