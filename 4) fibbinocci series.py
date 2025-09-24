terms = int(input("enter the number of terms "))
a,b = 0,1
print(f"Fibbinocci series of {terms} is ......")
for _ in range(terms):
    print(a)
    a,b = b, a+b
    
