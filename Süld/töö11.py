print("Tere, maailm!")
nimi=input("Madly:")
print(f"Tere, maailm! Tervitan sind{nimi}!")
vanus=int(input("16:")) #int() teisendab stringi täisarvuks
print(f"Tere, maailm! Tervitan sind{nimi}! Sa oled{vanus}aastad vana.") 

vanus=16 #int
eesnimi="Jaak" #str
pikkus=16.5 #float
print(f"Muutuja:{vanus},tüüp: {type(vanus)}")
print(f"Muutuja:{eesnimi}, tüüp:{type(eesnimi)}")
print(f"Muutuja:{pikkus}, tüüp:{type(pikkus)}")
print(f"Muutuja:{kas_käib_koolis}, tüüp:{type(kas_käib_koolis)}")


from random import * #randint
kommide_arv=randint(1,100) #koomide arv on juhuslik arv vahemikus 1-100)
print(f"Laual on{kommide_arv} kommi.")
kommide=int(input("Mitu koomi soovid laualt ära võtta? "))
koomide_arv -= kommide #koomide_arv väheneb kommide võrra
print(f"Laual on nüüd{kommide_arv} kommi.")


from math import * #pi,sqrt()
ümbermõõt=float(input("Sisesta puu ümbermõõt: ")) #teisenda stringi ujukomaarvuks
läbimõõt=ümbermõõt/pi
print(f"puu läbimõõt on {läbimõõt}.")


N=float(input("Sisesta ristkülik 1. külje pikkus: "))
N=float(input("Sisesta ristkülik 2. külje pikkus: "))
d=sqrt(N**2+M**2)
print(f"Ristküliku diagonaal on{d}.") 



aeg = float(input("Mitu tundi kulus sõiduks? "))
teepikkus = float(input("Mitu kilomeetrit sõitsid? "))
kiirus = teepikkus/aeg

print("Sinu kiirus oli " + str(kiirus) + " km/h") 


arv1=int(input("Sisesta 1. täisarv: "))
arv2=int(input("Sisesta 2. täisarv: "))
arv3=int(input("Sisesta 3. täisarv: "))
arv4=int(input("Sisesta 4. täisarv: "))
arv5=int(input("Sisesta 5. täisarv: "))
keskmine=(arv1+arv2+arv3+arv4+arv5)/5
summa=(arv1+arv2+arv3+arv4+arv5)
print(f"Arvude summa om {summa}.")
print(f"Arvude summa om {keskmine}.")
täisosa=summa/5
jääk=summa%5
print(f"Täisosa on {täisosa}.")
print(f"Jääk on {jääk}.")


print("@..@")
print ("----")
print("\__/")
print("^^ "" ^^ ") 


a=int(input("Sisesta 1. täisarvu: "))
b=int(input("Sisesta 2. täisarv: ")) 
b=int(input("Sisesta 3. täisarv: "))
P=a+b+c