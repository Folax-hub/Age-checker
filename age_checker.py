#age checker
def check_age(age):
    if age <18:
        print("You are not an adult.")
    else:
        print("You are an adult.")
check_age(int(input("Enter your age:")))