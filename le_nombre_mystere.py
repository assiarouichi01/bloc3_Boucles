a=37 
i=0
while True:
    n = int(input("Ton nombre : "))
    i +=1
    if n < a :
        print("Trop petit. ")
        continue
    elif n > a :
        print("Trop grand.") 
        continue
    else :    
        break
print(f"Bravo, trouvé en {i} essais.")





