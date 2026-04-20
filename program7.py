
n = int(input("Enter a number: "))
if n < 0:
    print("Factorial is not defined for negative numbers")
elif n == 0 or n == 1:
    factorial = 1
    print(f"Factorial of {n} is {factorial}")
else:
    # Calculate factorial using loop
    factorial = 1
    for i in range(1, n + 1):
        factorial = factorial * i
    
    print(f"Factorial of {n} is {factorial}")
