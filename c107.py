print("enter half pyramid in stars (*)")
n = int(input("enter amount fo rows"))
for i in range(n):
    for j in range(i+1):
        print("*" ,end="") 
    print()
