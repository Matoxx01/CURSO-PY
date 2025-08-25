import os

os.system('cls' if os.name == 'nt' else 'clear')

try:
    n1 = int(input("Enter the first number: "))
except:
    print("Error: Please enter a valid integer for the first number.")