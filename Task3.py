#TASK3
# Pasworrd generator
import random

length = int(input("Password ki length enter kare: "))

chars = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!@#$%^&*"

password = ""

while len(password) < length:
    password = password + random.choice(chars)

print("Password =", password)