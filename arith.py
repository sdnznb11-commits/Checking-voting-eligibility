# arith.py
import time

def returning(bool):
    if bool == "yes":
        return True
    else:
        return False
    

def valid_string(prompt):
    expected_response = ["yes","no"]
    while True:
        user_input = input(prompt).strip().lower()
        if user_input.isdigit():
            print("Error, this input cant be a number. \n please enter yes or no. \n")
            continue
        if user_input in expected_response:
            return user_input  
        elif user_input == "":
            print("Error,input can't be empty \n")
            continue
        else:
            print("Please enter 'yes' or 'no' \n")

def get_valid_integer(prompt):   
    while True:  
        user_input = input(prompt)
        try:
            return int(user_input) 
        except ValueError:
            print("Error, please enter a valid number \n") 

def is_valid_birth_year(birth_year):
    current_year = time.localtime().tm_year
    return 1950 <= birth_year <= current_year

def get_valid_birth_year():
    while True:
        birth_year = get_valid_integer("Enter your birth year: ")
        birth_year_input = str(birth_year)
        if birth_year_input == "":
          print("Error, birth year can't be empty. \n")
          continue
        if is_valid_birth_year(birth_year):
            return birth_year
        print("Please enter a realistic birth year (1950-present)\n")

def calculate_age(birth_year):
    return time.localtime().tm_year - birth_year

