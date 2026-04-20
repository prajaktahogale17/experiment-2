n=int(input("Enter a number: "))

reverse=0
temp=n
while temp>0:
    digit=temp%10
    reverse=reverse*10+digit
    temp//=10   
print(f"Reverse of {n} is {reverse}")