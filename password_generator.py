# PASSWORD GENERATOR
# ==================


import random

import string

def generate_pswrd(length):
    
    lowercase = string.ascii_lowercase

    uppercase = string.ascii_uppercase

    digits = string.digits

    punctuations = string.punctuation

    space = " "

    charectors = lowercase + uppercase + digits + punctuations + space

    if length >= 4:
        
        for i in range(length):
            
            password = (random.choice(charectors))
            
            print(password,end = "")

        print()
        
        print("Save it cautiously for your future use. Thank you.")

    else:

        print("Thhe length of the password should be atleast 4")

print('''Hey,what's up!
  Having problems with generating  passwords.
  If so let me try to help you.''')

length = int(input("Enter the lenth of the password you wish to create: "))

generate_pswrd(length)

