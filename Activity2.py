n=int(input("Enter any number:"))

for x in range(1,n+1):
    if x%3==0:
        print("buzz")
    elif x%5==0:
        print("fizz")
    elif x%15==0:
        pass
    elif x%19==0:
        print("twist")
    else:
        print(x)