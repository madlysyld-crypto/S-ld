while True:
    print("Vali ts�kkel: ")
    print("1. while True ja break")
    print("3. for-ts�kkel")
    print("4. V�lju") 
    Valik=input("Sisesta valik (1-4): ")
    
    if valik=="1":
    
        #v�ljasta paaritud arv kuni 30
        #while tingimusega 
        print("Paaritud arvud kuni 30. Kasutame while tingimust") 
        x = 0
        while x < 30:
             if x % 2 == 1:
                 print(x, end=" ") 
             x += 1   
    elif valik=="2":
        #while True ja break
        print("\nPaaritud arvud kuni 30. Kasutame while true ja break")
        x = 0
        while True:
            if x % 2 ==1:
                print(x, end=" ")
            x +=1
            if x >=30:
               break
    elif valik=="3":
        #for-ts�kkel
        print("\nPaaritud arvud kuni 30. Kasutame for-ts�klit")
        for x in range(30):  #range(0,30,1) annab vahemiku 0,1,2,...,29
            if x % 2 ==1:
                print(x, emd=" ") 
    elif valik=="4":
          print("Väljun")
          break
    else:
          print("Viga: valik peab olema 1-4") 

while True:
    print("Vali :")
    valik=input("Üsenasded 1-7, 0-väjumiseks")
    if valik=="1":
        print("Valisid 1. Sisestatakse 15 arvu. Määrata, mitu neist on täisarvud.")
        for i in range (15):
            try:
                arv=float(input(f"Sisesta {i+1}. arv:"))
                if arv.is_integer():
                    print(f"{arv} on täisarv.")
                else:
                    print(f"{arv} ei ole täisarv.")
            except ValueError:
                print("Vale sisend! Palun sisesta arv.")
    elif valik=="2":
        print("Valisid 2. Küsi  kasutajalt arv A ja leia kõigi naturaalarvude summa vahemik 1 kuni A.")
        while True:
            try:
                A=int(input("Sisesta naturaalarv A: "))
                if A < 1:
                    print("Vale sisend! Palun sisesta naturaalarv (A >=1).")
                    continue
                else:
                    break
            except ValueError:
                print("Vale sisend! Palun sisesta täisarv.")
        for i in range(1, A + 1):
            summa += i
        print(f"Kõige naturaalarvude summa vahemikus 1 kuni {A} on: {summa}")
    elif valik=="3":
       print("Valisid 3. Sisesta 8 arvu. Leida nende korrutis (ainult positiivseda arvude puhul).")
       korrutis = 1 
       for i in range(8):
          try:
                arv=float(input(f"Sisesta {i+1}. arv: "))
                if arv > 0:
                   korrutis *= arv
                else:
                    print(f"{arv} ei ole positiivne arv.")
          except ValueError:
              print("Vale sisend! Palun sisesta arv.")
       print(f"Positiivsete arvude korrutis on: {korrutis}") 
    elif valik=="4":
        print("Valisid 4. koosta programm, mis väljastab ekraanil arvude ruudud vahemikus 10 kuni 20")
        for i in range(10, 21):
            print(f"{i}ruutu on: {i**2}")
    elif valik=="5":
        print("Valisid 5. Koosta programm, mis arvutab ainult negatiivsete arvude summa N sisestatud arvu seast. N väärtus sisestatakse klaviatuurilt")
        while True:
            try:
                N=int(input("Sisesta täisarv N: "))
                break
            except ValueError:
               print("Vale sisend! Palun sisesta täisarv.")
        summa=0
        for i in range(N):
            try:
                arv = float(input(f"Sisesta{i+1}. arv: "))
                if arv < 0:
                    summa += arv
            except ValueError:
                print("Vale sisend! Palun sisesta arv.")
        print(f"Negatiivsete arvude summa on: {summa}")
    elif valik=="6":
        print("Valisid 6") 
        print(""Klaviatuuutilt sisestatakse N arvu. Koosta programm, mis määrab sisestatud arvude seast: negatiivsete arvude arvu, positiivsete arvude arvu,nullide arvu.(N väärtus sisestatakse klaviatuuril))
    negatiivsed = 0
    positiivsed = 0
    nullid = 0
    for i in range(N):
        try:
            arv=float(input(f"Sisesta {i+1}. arv: "))
            if arv < 0:
                negatiivsed += 1
            elif arv > 0:
                positiivsed += 1
            else:
                nullid += 1
        except ValueError:
            print("Vale sisend! Palun sisesta arv.")
    print(f"Negatiivsete arvude arv: {negatiivsed}")
    print(f"Positiivsete arvude arv: {positiivsed}")
    print(f"Nullide arv: {nullid}")
elif valik=="7":
        print("Valisid 7. Väljastada ekraanile arvud, mis on K-ga jaguvad vahemikust [A, B].")
        while True:
            try:
                A=int(input("Sisesta täisarv A: "))
                B=int(input("Sisesta täisarv B: "))
                C=int(input("Sisesta täisarv C: "))
                if A > B:
                    print("Vale sisend! A peab olema väiksem või võrdne B-ga.")
                    continue
                break
            except ValueError:
                print("Vale sisend! Palun sisesta täisarv.")
        for i in range (A, B + 1 ):
            if i % K ==0:
                print(f"{i} on {K}-ga jaguv.")
        elif valik=="0":
                 print("Väljumine...")
                 break
        else:
        print("Vale valik!")

#Koosta programm, mis prindib tollide ja sentimeetrite teisendustabeli(1 toll = 2,5 cm) väärtuste jaoks 1 kuni 20 tolli. 

print(f"{'Tollid':<10} | {'Sentimeetrid':<15}")
print("-" * 26)

for tollid in range(1, 21):
    sentimeetrid = tollid * 2.5
    print(f"{tollid:<10} | {sentimeetrid:<15.1f}")


    #9️⃣ Panka pandi S eurot 3% intressiga.Määrata, kui suureks summa muutub N aasta järel.


S = float(input("Sisesta algsumma (eurodes): "))
N = int(input("Sisesta aastate arv: "))

for aasta in range(N):
    S = S * 1.03  # suurendame summat 3% võrra igal aastal

print(f"Summa {N} aasta järel on {round(S, 2)} eurot.")  


#1️⃣2️⃣ Heina niitmise brigaadis on N niidukit.Esimene niiduk töötas m tundi, iga järgmine 10 minutit rohkem kui eelmine.Leia, kui mitu tundi töötas kogu brigaad kokku.

N = int(input("Sisesta niidukite arv (N): "))
m = float(input("Sisesta esimese niiduki tööaeg tundides (m): "))

koguaeg = N * m + (N * (N - 1)) / 12

print(f"Kogu brigaad töötas kokku {koguaeg:.2f} tundi.")