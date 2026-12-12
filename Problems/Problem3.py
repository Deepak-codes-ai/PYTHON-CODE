# try:
#     num = int(input("Enter the number : "))
#     print(10 / num)

# except ValueError:
#     print("Invalid input. Please enter a valid integer.")

# except ZeroDivisionError:
#     print("Error: Division by zero is not allowed.")

# finally:
#     print("Execution completed.")


class AgeError(Exception):
    pass


age = 19
try:
    if age < 18:
        raise AgeError("Age is less than 18. Access denied.")

except AgeError as e:
    print(e)
