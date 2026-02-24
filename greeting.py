# Tervitus
# Küsi kasutaja perekonnanime
last_name = input("Sisestage oma perekonnanimi:")
# Küsi kasutaja sugu
gender = input("Sisestage oma sugu (m/n):")
# Kui kasutaja valib „m“, väljasta: „Tere, härra [Perekonnanimi]!“
if gender == "m":
    print(f"Tere, härra {last_name}!")
# Muidu, lui kasutaja valib „n“, väljasta: „Tere, proua [Perekonnanimi]!“
elif gender == "n":
    print(f"Tere, proua {last_name}!")
# Muidu, kui kasutaja sisestab midagi muud, väljasta: „Tere tulemast, [Perekonnanimi]! (sugu ei olegi tähtis).“
else:
    print(f"Tere tulemast, {last_name}! (sugu ei olegi tähtis).")