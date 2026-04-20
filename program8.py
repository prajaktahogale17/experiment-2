# Program to display Fibonacci series

# Input
n = int(input("Enter the number of terms: "))

# Validate input
if n <= 0:
    print("Please enter a positive number")
elif n == 1:
    print("Fibonacci series:")
    print(0)
else:
    # Initialize first two terms
    a, b = 0, 1
    
    print("Fibonacci series:")
    print(a, end=" ")
    
    # Generate and display Fibonacci series
    for i in range(1, n):
        print(b, end=" ")
        # Calculate next term
        c = a + b
        a = b
        b = c
    
    print()  # New line at the end
