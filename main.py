from capability import is_user_adult , is_user_citizen , rejecting_reason, is_user_signed, is_user_criminal
from arith import get_valid_integer


result = []
dec = "="*50 #for decuration
space = "\n"*20

print(dec)
name = input("please enter your name: ")
while name.isdigit() or name == "":
    #checking it users name is valid or not
    if name.isdigit():
        print("Error, name cant be a number.\n")
        name = input("please enter your name: ")
    else:
        print("Error, name cant be empty.\n")
        name = input("please enter your name: ")


print(space)
print(dec)
print(f"welcome {name}!")
print("this is a checking eligibility test. \n to check if youre allowed to vote or not.")
start = input("are you reasy to get the test(press Enter)?: ")

#to check if the user pressed enter or not
while start.isdigit():
    print("Error, this can't be a number.\n plese press Enter to start")
    start = input("are you reasy to get the test(press Enter)?: ")
while start != "":
    print("please press Enter to continue./n")
    start = input("are you reasy to get the test(press Enter)?: ")



print(space)
print(dec)

is_adult= is_user_adult()
result.append(is_adult) #adding result to the list
print(dec)

print(space)
print(dec)
is_citizen = is_user_citizen()
result.append(is_citizen)#adding result to the list
print(dec)

print(space)
print(dec)
is_signed = is_user_signed()
result.append(is_signed)#adding result to the list
print(dec)


print(space)
print(dec)
is_criminal = is_user_criminal()
result.append(is_criminal)#adding result to the list
print(dec)


rejecting = rejecting_reason(is_adult,is_citizen, is_signed,is_criminal)


if False not in result:
    print(space)
    print(dec)
    print(f"{name}, you're allowed to vote!")
    print(dec)
else:
    print(space)
    print(dec)
    print(f"sorry {name}, you're not allowed to vote, for these reasons:")
    for reason in rejecting:
        print(f"-{reason}")

    print(dec)
