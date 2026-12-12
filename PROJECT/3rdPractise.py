# Factorial
# n = int(input("Enter a number to calculate factorial: "))

# fact = 1

# if n < 0:
#     print("Factorial is not defined for negative numbers")
# else:
#     for i in range(1, n + 1):
#         fact = fact * i

#     print("Factorial : ", fact)


# number is print or not

# n = int(input("Enter a number to check if it's prime: "))

# if n <= 1:
#     print("Not Prime")
# else:
#     for i in range(2, n):
#         if n % i == 0:
#             print("Not prime")
#             break
#         else:
#             print("Prime")
#             break


# fibinacci Series

# n = int(input("Enter a number of terms: "))

# a = 0
# b = 1

# for i in range(n):
#     print(a, end=" ")

#     c = a + b
#     a = b
#     b = c


# Armstrong numbers

# num = int(input("Enter a number to calculate if its armstrong or not: "))

# tem = num
# total = 0
# power = len(str(num))

# while tem > 0:
#     digit = tem % 10
#     total += digit**power
#     tem //= 10

# if total == num:
#     print(num, "is an Armstrong number")
# else:
#     print(num, "is not an Armstrong number")


# palindrome

# text = input("Enter a string to check if it's a palindrome: ")

# if text == text[::-1]:
#     print(text, "is a palindrome")
# else:
#     print(text, "is not a palindrome")


# Count vowels and consonants

text = input("Enter a string to count vowels and consonants: ")

count = 0

for ch in text:
    if ch.lower() in "aeiou":
        count += 1

print("Number of vowels:", count)
