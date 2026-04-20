a=float(input("enter first number:"))
b=float(input("enter second number:"))
c=float(input("enter third number:"))

if a>b and a>c:
    print(f"{a} is the greatest number.")   
elif  b>c:
    print(f"{b} is the greatest number.")
else:
    print(f"{c} is the greatest number.")
