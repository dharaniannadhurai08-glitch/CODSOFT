import random
import string

def generate_password(length):
    characters = string.ascii_letters + string.digits + string.punctuation
    password = ""

    for i in range(length):
        password += random.choice(characters)

    return password

# User input
length = int(input("Enter the length of the password: "))

# Generate and display password
generated_password = generate_password(length)
print("Generated Password:", generated_password)
