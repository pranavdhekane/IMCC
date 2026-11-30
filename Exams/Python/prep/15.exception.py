class InvalidAgeException(Exception):
    pass

try:
    age = int(input("Enter age: "))

    if age < 18:
        raise InvalidAgeException("Age must be more than 18")
    
except ValueError as e:
    print("Age must be a number")

except InvalidAgeException as e:
    print(e)

else:
    print("eligible to vote")

finally:
    print("done")