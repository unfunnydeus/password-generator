import secrets
import string

length = int(input("Enter password length: "))

def generate_password(length):
    if length < 8:
        raise ValueError("Password must be at least 8 characters long")

    char = string.printable.strip()
    password = ''
    for _ in range(length):
        password += secrets.choice(char)
    return password

password = generate_password(length)
print(password)


