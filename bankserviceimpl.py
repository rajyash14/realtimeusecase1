def check_nationality(nationality):
    return nationality.lower() == "indian"

def check_age(age):
    return age >= 18

def check_amount(amount):
    return amount >= 10000

user_nationality = input("Enter your nationality: ")
user_age = int(input("Enter your age: "))
user_amount = float(input("Enter opening deposit amount: "))

if check_nationality(user_nationality) and check_age(user_age) and check_amount(user_amount):
    print("Result: True | Message: Your account is opened.")
else:
    print("Result: False | Message: Declined: You do not meet all criteria.")