password = input("Enter your password: ")

score = 0

# Check password length
if len(password) >= 8:
    score += 1
    print("Length: Good")
else:
    print("Length: Too short")

# Check uppercase letters
if any(char.isupper() for char in password):
    score += 1
    print("Uppercase: Present")
else:
    print("Uppercase: Missing")

# Check lowercase letters
if any(char.islower() for char in password):
    score += 1
    print("Lowercase: Present")
else:
    print("Lowercase: Missing")

# Check numbers
if any(char.isdigit() for char in password):
    score += 1
    print("Numbers: Present")
else:
    print("Numbers: Missing")

# Check special characters
if any(not char.isalnum() for char in password):
    score += 1
    print("Special characters: Present")
else:
    print("Special characters: Missing")

# Display password strength
print("\nPassword Strength:")

if score <= 2:
    print("Weak Password")
elif score <= 4:
    print("Medium Password")
else:
    print("Strong Password")