print("Hello world!")
print("Hello world!") 


print("ma õpin",1,".kursusel") #print väljastab info ekraanile 
print("Aasta on",2026) 

kursus=1 #int
aasta=2026 #int

print("Ma õpin",kursus,".kursusel") #print väljastab info ekraanile
print("Aasta on",aasta)

print("Aastal",aasta+1,"olen juba" ,kursus+1," kursusel") 

print("2026","10","01",sep="/") #sep=" "määrab, mis eraldab väljastatavaid väärtusi
print("Sama",end="")#end="/n" määrab, mis pannakse lõppu, vaikimisi on see reavahetus
print("rida") 

#Sisendamine
nimi=input("Madly:") #funktsioon, mis võimaldab kasutajal sisestada väärtust
print("Tere",Madly,"!") #print väjastab info ekraanile 

#Teised andmetüübid 
a = input("Esimene arv: ") 
b = input("Teine arv: ")
print(a + b) 

a = int(input("Esimene arv: "))  #int ("17")>17,float 17.0->17.0
b = int(input("Teine arv: "))
print(a + b)

#Põhioperatsioonid
print("Liitminr:")
a=float(input("Esimene arv:"))
b = float(input("Teine arv: "))
print(a ,"+",b,"=" ,a + b)

print("Lahutamine: ")
a = float(input("Esimene arv: "))
b = float(input("Teine arv: "))
print(a, "–" ,b, "=" ,a – b)

#Tõeväärtused
p = True #5 > 3
q = False # 2 > 4
print(not p, p and q, p or q) #->False
print(5 > 3 and 2 > 4) #->True 


#Formatimine
nimi = "Mari"
punktid = 87
print(f"{nimi} sai {punktid} punkti.") 

hind = 19.9
kogus = 3
print(f"Kokku: {hind * kogus:.2f} eurot") #ümardab kahe komakohani

#Matemaatiline funktsioonid
import math

print("Pii väärtus:", math.pi) # Pii väärtus
print("?16 =", math.sqrt(16)) # Ruutelement
print("sin(?/2) =", math.sin(math.pi / 2)) # Sinus
print("sin(30°) =", round(math.sin(math.radians(30)), 2)) # Sinus
print("5! =", math.factorial(5)) # Faktoriaal 1*2*3*4*5=120 

from math import*
from datetime import *
tana=date.today()
print(f"Täna on {tana}")
# 27/12/2022
tana = tana.strftime("%d/%m/%Y") 
print(tana1)
# December 27, 2022
tana = tana.strftime("%B %d, %Y")
print(tana2)
# 12/27/22
tana = tana.strftime("%m/%d/%y")
print(tana3)
# Dec-27-2022
tana = tana.strftime("%b-%d-%Y")
print(tana4) 


aasta=tana.year
kuu=tana.month
paev=tana.day
print(f"Tänane aasta:{aasta}, kuu: {kuu}, päev: {paev}") 
kuulõpuni=date(aasta, kuu+1, 1) - tana
aastalõpuni=date(aasta+1, 1 1) - tana
print(f"Jäänud päevi kuu lõpuni: {kuulõpuni.days}") 
print(f"Jäämud päevi aasta lõpuni: {aastalõpuni.days}") 


print("Tehe 3 + 8 / (4 - 2) * 4", 3 + 8 / (4- 2) * 4) 
print("Tehe 3 + 8 / (4 - 2) * 4", 3 + 8 / (4- 2) * 4)
print("Tehe 3 + 8 / (4 - 2) * 4", 3 + 8 / (4- 2) * 4) 
 
try:
    R=float(input("Sisesta ringi raadius R:")) 
    ruudu_pindala=(2*R)**2
    ruudud_ymbermoot=4*(2*R)
    ringi_pindala=pi*R**2
    ringi_ymbermoot=2*pi*R 
    ptint(f"Ruudu pindala: {ruudu_pindala}, \nruudu ümbermööt: {ruudu_ymbermoot}, \nringi pindala {ringi_pindala}, \nringi ümbermõõt {ringi_ymbermoot}, \nruudu pindala {ruudu_pindala} ")
except ValueError:
    print("Palun sisesta kehtiv arv.")   



Maa_raadius=6378 # km
Mundi_dia=2 # cm
Mundi_raadius=Mundi_dia/2 # cm

Maa_ymbermot=2*pi*Maa_raadius*1000 # cm
Mundi_arv=Maa_ymbermoot/Mundi_ymbermoot
print(f"2-euroseid münte on vaja: {Mundi_arv:.of}") 



try:
  x = int(input("Sisesta arv:"))
  x = 5
  if x > 0:
    print("Positiivne arv") 
     print("See rida on ka if_i sees")
  print("See rida täidetakse alati") 
except ValueError:
    print("Palun sisesta kehtiv täisarv.") 

    # if...else lause
    try:
        x=int(input("Sisesta arv: "))
        if x == 1: 
            print("õige")
        else:
            print("vale")
    except ValueError:
        print("Palun sisesta kehtiv täisarv.")


vastus = input("Kas soovid jätkata? (jah/ei) ") 
#vastus="Jah" või vastus="Jah" vastus="Jah"
if vastus.lower() == "jah":
    print("Jätkame!")
else:
    print("Head aega!") 



try:
    summa = flood(input("Sisesta summa: "))
    if summa<2000:
        hind=summa*0.8
    elif summa>1000:
        hind=summa*0.9
    else:
        hind=summa
    print("hind:", hind)
except ValueError:
    print("Palun sisesta täisarv.")






