message = input("fill yor you name/enter your message")
for letter in message:
    if  letter=="E"or letter=="e":
        print("e is found")
        break
    else:
        print("e not found. the character that was found is",letter)    