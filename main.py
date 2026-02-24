"""
# Algus
# Küsi kasutajalt "Mis päev on homme? (tööpäev/puhkepäev)"
# Salvesta vastus muutujasse day
# Kui day on võrdne sõnaga "tööpäev", siis väjasta: "Ma lähen magama, head ööd!"
# Muidu, kui day on võrdne sõnaga "puhkepäev", siis väjasta: "Veel üks osa Netflixist!"
# Muidu, kui sisestus ei olnud õige, siis väljasta ekraanile: "Vale väärtus!"
# Lõpeta programm

day = input("Mis päev on homme? (tööpäev/puhkepäev): ")
if day == "tööpäev":
    print("Ma lähen magama, head ööd!")
elif day == "puhkepäev":
    print("Veel üks osa Netflixist!")
else:
    print("Vale väärtus!") 
"""

""" 
#Finantsnõustaja
# Algus
print("Tere tulemast programmi 'Finantsnõustaja!")
print("Sinu isiklik nõustaja ei tee emotsionaalseid oste.")
# Küsi kui palju on raha
money = int(input("Kui palju raha on sul praegu?"))
# Kui raha on alla 2500, siis väljasta: "Sul pole piisavalt raha. Ole kannatlik ja kogu edasi" 
if money < 2500:
    print("Sul pole veel piisavalt raha. Ole kannatlik ja kogu edasi!")
# Muidu, kui raha on täpselt 2500, siis väljasta: "Palju õnne, saad osta uue iPhone 17 Pro sularahas!"
elif money == 2500:
    print("Palju õnne, saad osta uue iPhone 17 Pro sularahas!")
# Muidu, kui raha on üle 2500, siis väljasta: "Saad osta iPhone 17 Pro ja veel jääb raha üle!"
else:
    print("Saad osta iPhone 17 Pro ja veel jääb raha üle!") 
"""

""" #Sammulugeja
#Algus
# Eesmärk on kõndida 10000 sammu
goal = 10000
# Küsi, kui palju samme on tehtud
steps = int(input("Mitu sammu oled juba teinud?:"))
# Arvuta läbitud sammude protsent
percent = (steps/goal) * 100
# Väljasta protsendi väärtus ekraanile
print(f"{percent}%")
# Kui sisend on alla 50%, siis väljasta: "Alles poolel teel, liigu edasi!"
if percent < 50:
    print("Alles poolel teel, liigu edasi!")
# Muidu, kui sisend on 51% kuni 75%, siis väljasta: "Tubli, oled peaaegu kohal!"
elif percent < 75:
    print("Tubli, oled peaaegu kohal!")
# Muidu, kui sisend on 76% kuni 99%, siis väljasta: "Suurepärane, oled peaaegu kohal!"
elif percent < 100:
    print("Suurepärane, oled peaaegu kohal!")
# Muidu, kui sisend on 100% või rohkem, siis väljasta: "Palju õnne, oled eesmärgi täitnud!"
else:
    print("Palju õnne, oled eesmärgi täitnud!") """

""""""
