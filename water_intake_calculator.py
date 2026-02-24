#Veejoomise kalkulaator
goal = 8
klaas = int(input("Mitu klaasi vett oled ära joonud?"))
percent = (klaas/goal) * 100
if percent < 50:
    print("Joo rohkem vett, keha vajab seda!")
elif percent < 100:
    print("Tubli, jätka samas vaimus!")
else:
    print("Suurepärane, oled oma päevase eesmärgi täitnud!")