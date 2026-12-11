
import mymath

print("1. Factorial")
print("2. Prime Number")
print("3. Reverse Number")

choice = input("Enter your choice: ")

n = int(input("Enter a number: "))

if choice == "1":
    print("Factorial:", mymath.factorial(n))

elif choice == "2":
    if mymath.is_prime(n):
        print("It is a Prime Number")
    else:
        print("It is not a Prime Number")

elif choice == "3":
    print("Reverse Number:", mymath.reverse_number(n))

else:
    print("Invalid choice")
