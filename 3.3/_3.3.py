print("*** Arvu uurimine ***")
print()
while True: #Koolon oli puudu
    try:
        arv = abs(int(input("Sisesta täisarv => "))) #Üks sulg oli puudu
        break
    except ValueError:
        print("See ei ole täisarv") 
if arv == 0: #Juttumärkid ei käi sinna
    print("Nulliga pole mõtet midagi teha")
else:
    b = arv
    summa = 0
    suurim = 0 #Üks võrdus märk oli liiga palju
    while b > 0:
        number = b % 10 #Vale märk oli
        summa += number #+ oli valel pool
        if number > suurim: #Valed pidi oli suurem kui märk
            suurim = number
        b = b // 10
    print("Numbrite summa:", summa) #Koma oli puudu
    print("Suurim number:", suurim)
    print()
    tagurpidi = 0
    while b > 0:
        tagurpidi = tagurpidi * 10 + b % 10
        b = b // 10
    print("Tagurpidi arv:", tagurpidi)
    if tagurpidi == arv: #Üks võrdusmärk oli puudu
        print("Arv on palindroom") #Vale juttumärk oli
    else:  #Koolon oli puudu
        print("Arv ei ole palindroom")  


#Kontrolli numbrite summa abil, kas arv jagub 3-ga. Arv jagub 3-ga, kui tema numbrite summa jagub 3-ga. 

arv = int(input("Sisesta täisarv => "))
if arv % 3 == 0:
    print(f"Arv {arv} jagub 3ga.")
else:
    print(f"Arv {arv} ei jagu 3ga.")