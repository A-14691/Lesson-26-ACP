import random
import string

def generate_password(length):
    if length < 3:
        return "Password length should be at least 3"

    # Ensure at least one of each type
    lower = random.choice(string.ascii_lowercase)
    upper = random.choice(string.ascii_uppercase)
    digit = random.choice(string.digits)

    # Remaining characters
    remaining = random.choices(
        string.ascii_letters + string.digits, 
        k=length - 3
    )

    # Combine all characters
    password_list = [lower, upper, digit] + remaining

    # Shuffle the password
    random.shuffle(password_list)

    # Convert list to string
    password = ''.join(password_list)
    return password

# Example usage
length = int(input("Enter password length: "))
print("Generated Password:", generate_password(length))