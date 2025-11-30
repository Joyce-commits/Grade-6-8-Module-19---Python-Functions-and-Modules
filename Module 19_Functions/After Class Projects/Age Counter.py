try:
    age = int(input("Enter your age: "))
    if age < 18:
        raise ValueError
    else:
        print("Eligible for driving license.")
    
    
except ValueError as ex:
    print("Not eligible for driving license.")
    
    