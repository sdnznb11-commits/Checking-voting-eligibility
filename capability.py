# capability.py
from arith import get_valid_birth_year, calculate_age , valid_string , returning

def is_user_adult():
    #checking if user is above 18
    birth_year = get_valid_birth_year()
    age = calculate_age(birth_year)
    if age >= 18:
        return True
    else:
        return False

def is_user_citizen():
    #checking if user is a citizen
    response = valid_string("are you a ctizen?(yes/no): ")
    return returning(response)


def is_user_signed():
    response = valid_string("did you signed to the voting before?(yes/no): ")
    return returning(response)

def is_user_criminal():
    response = valid_string("do you have any criminal record?(yes/no): ")
    if response == "no":
        return True
    else:
        return False
    
def rejecting_reason(is_adult,is_citizen, is_signed, is_criminal):
    #this function will be used later to tell the users why was he rejected
    reasons = []

    if not is_adult:
        reasons.append("because youre not adult.")

    if not is_citizen:
        reasons.append("because youre not a citizen.")
    if not is_signed:
        reasons.append("because youre not signed up to vote.")
    if not is_criminal:
        reasons.append("because you got criminal records.")
    return reasons