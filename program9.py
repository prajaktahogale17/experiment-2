n=int(input("Enter a number: "))
n=abs(n)
count=0
if n==0:
    count=1
    print("Number of digits is 1")
elif n>0:
    while n>0:
        count+=1
        n//=10
    print(f"Number of digits is {count}")