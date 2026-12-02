eesnimi = input("Sisesta eesnimi: ")

if eesnimi.lower() == "juku":
    print("Lähme Jukuga kinno!")
    
    if eesnimi.isupper():
        print("Ära karju, Juku!")
        
    vanus_tekst = input("Sisesta Juku vanus: ")
    
    if vanus_tekst.isdigit():
        vanus = int(vanus_tekst)
        
        if vanus < 0 or vanus > 100:
            print("Viga andmetes!")
        elif vanus < 6:
            print("Pilet on tasuta.")
        elif vanus <= 14:
            print("Vaja on osta lastepilet.")
        elif vanus <= 65:
            print("Vaja on osta täispilet.")
        else:
            print("Vaja on osta sooduspilet.")
    else:
        print("Veateade: vanus peab olema täisarv!")
else:
    print("Täna kinno ei minda.")


nimi1=input("Sisesta esimene inimese nimi: ")
nimi2=input("Sisesta teine inimese nimi: ")
print(F"Tere {nimi1.capitalize()} ja {nimi2.capitalize()}")
if nimi1.isalpha() and nimi2.isalpha():
    if nimi1 in ["Joonas," "Kenneth"] and nimi2 in ["Joonas","Kenneth"]:
        print(f"Inimesed{nimi1.capitalize()} ja {nimi2.capitalize()} on täna pinginaabrid")
    else:
        print("Inimesed ei ole täna pinginaabrid. ")
else:
    print("Palun sisesta nimed õigesti.") 



pikkus=float(input("Sisesta toa pikkus meetrites: "))
laius=float(input("Sisesta toa laius meetrites: "))
pindala=pikkus*laius
print(f"Toa pindala on {pindala} ruutmeetrit.")
remont=input("Kas soovid remonti teha? (Jah/Ei)")
if remont.lower() =="Jah"
    rm_hind=float(input("Sisesta ruutmeetri hind: "))
    remont_hind=pindala*rm_hind
    print(f"Põranda vahetamise hind on {remont_hind} eurot.")
    prof=input("Kas kasutad proessionaali abi? (Jah/Ei)")
    if prof.lower() == "Jah"
       too_hind=float(input("Sisesta töö hind ruutmeetri kohta: "))
       koguhind=remont_hind + (pindala*too_hind)
       print(f"Remondi koguhind koos tööga on {round(koguhind,2)} eurot.")
else:
    print("Remonti ei tehta.") 


try:
    alghind=float(input("Sisesta toote alghind eurodes: "))
    if alghind > 700:
        hind=alghind*0.7
    else:
         hind=alghind
    print(f"Lõplik hind on {round(hind,2)} eurot.")
except ValueError:
    print("Palun sisesta hind numbrina.")


try:
    temperatuur=float(input("Sisesta toatemperatuur kraadides: "))
    if temperatuur > 18:
        print("Toatemperatuur on üle 18 kraadi.")
    else:
        print("Toatemperatuur on 18 kraadi või madalam.")
except ValueError:
    print("Palun sisesta temperatuur numbrina.")

