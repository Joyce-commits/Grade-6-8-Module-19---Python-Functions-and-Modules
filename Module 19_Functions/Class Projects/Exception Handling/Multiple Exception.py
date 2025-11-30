# Multiple Exceptional Handling

try:
    age = int(input("Enter your age: "))
    print(age)
    
    a = 10 / 0
    print(a)
    
    
except ValueError as ex:
    print("Only numbers are allowed.")
    
except ZeroDivisionError as ex:
    print("Division by zero is not allowed.")
    
else:
    print("No exceptions occurred.  ")
    
finally:
    print("Execution completed.")

    
    