
# Ask for user's name
name = input("What's your name? ") 

# Remove whitespace from str
name = name.strip()

# Capitalize user's name
name = name.capitalize().title().strip()
name = name.upper()
name = name.count("A")

# Say hello to the user
#print("hello",{name})
print(f"hello, {name}")



