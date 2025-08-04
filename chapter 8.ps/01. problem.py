def greatest(a,b,c):
    if(a>b and a>c):
        return a
    elif(b>a and b>c):
        return b
    elif(c>b and c>a):
        return c
    else:
        print("thank you")

a=int(input("emter a number:"))
b=int(input("emter a number:"))
c=int(input("emter a number:"))
 
print(greatest(a,b,c))
    
    