# Accepting a character from the user

ch = input("Enter a character: ")

# Checking whether the character is a vowel or consonant

if ch.lower() in 'aeiou':
    print("The character is a Vowel.")
else:
    print("The character is a Consonant.")