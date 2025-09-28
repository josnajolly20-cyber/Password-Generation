# PASSWORD GENERATOR (FINAL)
# ==================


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
    
    mandatory_charectors = []

    mandatory_charectors.append(random.choice(uppercase))

    mandatory_charectors.append(random.choice(lowercase))

    mandatory_charectors.append(random.choice(digits))

    mandatory_charectors.append(random.choice(punctuations))

    optional_charectors = lowercase + uppercase + digits + punctuations + space

    for i in range(length-4):
          
       mandatory_charectors.append(random.choice(optional_charectors))

       random.shuffle(mandatory_charectors)
       
       Password = "".join(mandatory_charectors)

       print(Password,end="")
       
       print()

print('''Hey,what's up!
  Having problems with generating  passwords.
  If so let me try to help you.''')

length = int(input("Enter the length of the password you wish to create: "))

generate_pswrd(length)

print("Save it cautiously for your future use. Thank you.")

