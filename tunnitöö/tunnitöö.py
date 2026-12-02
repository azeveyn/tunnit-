ostud = ["õun", "banaan", "piim"]
hinnad = [1.5, 1.2, 0.9]
ostukorv = []

for ost in ostud:
    while True:
        kogus = input(f"Kui palju {ost} soovid osta? (kirjuta 'ei', kui ei soovi): ")

        if kogus.lower() == "ei":
            break
        elif kogus.isdigit():
            kogus = int(kogus)
            if kogus > 0:
                hind = hinnad[ostud.index(ost)]
                summa = round(kogus * hind, 2)
                ostukorv.append((ost, kogus, hind, summa))
                break
            else:
                print("Kogus peab olema suurem kui 0!")
        else:
            print("Vale sisend! Palun sisesta täisarv.")

kokku = 0
print("\nTšekk:")

for ost in ostukorv:
    kokku += ost[3]
    print(f"{ost[0]} - {ost[1]} tk - {ost[2]} € - {ost[3]} €")

print(f"Kokku: {round(kokku, 2)} €")

hinded = [4, 5, 3, 5, 2, 4, 5]

arv = len(hinded)
keskmine = round(sum(hinded) / arv, 2)
parim = max(hinded)
halvim = min(hinded)
viite_arv = hinded.count(5)

print(f"Hinnete arv: {arv}")
print(f"Keskmine hinne: {keskmine}")
print(f"Parim hinne: {parim}")
print(f"Halvim hinne: {halvim}")
print(f"Viite arv: {viite_arv}")

paevad = [
    "esmaspäev",
    "teisipäev",
    "kolmapäev",
    "neljapäev",
    "reede",
    "laupäev",
    "pühapäev"
]

sisend = input("Sisesta nädalapäeva number (1–7): ")

if sisend.isdigit():
    number = int(sisend)
    if 1 <= number <= 7:
        print(paevad[number - 1])
    else:
        print("Viga! Number peab olema vahemikus 1–7.")
else:
    print("Viga! Palun sisesta täisarv.")


arvud = []

for i in range(5):
    arv = float(input(f"Sisesta {i + 1}. arv: "))
    arvud.append(arv)

print("Sisestamise järjekorras:", arvud)
print("Tagurpidi järjekorras:", arvud[::-1])
print("Kasvavalt sorteerituna:", sorted(arvud))

import random

arvud = [random.randint(1, 100) for _ in range(10)]
paaris = []
paaritud = []

for arv in arvud:
    if arv % 2 == 0:
        paaris.append(arv)
    else:
        paaritud.append(arv)

print("Algne list:", arvud)
print(f"Paarisarvud ({len(paaris)} tk):", paaris)
print(f"Paaritud arvud ({len(paaritud)} tk):", paaritud)

lause = input("Sisesta lause: ")

# Eemaldame kirjavahemärgid ja jagame lause sõnadeks
sonad = [sona.strip(".,!?;:\"'()-") for sona in lause.split() if sona.strip(".,!?;:\"'()-")]

if sonad:
    sonade_arv = len(sonad)
    pikim_sona = max(sonad, key=len)
    tahestikuline = sorted(sonad, key=str.lower)

    print(f"Sõnade arv: {sonade_arv}")
    print(f"Pikim sõna: {pikim_sona}")
    print("Sõnad tähestiku järjekorras:", tahestikuline)
else:
    print("Sa ei sisestanud ühtegi sõna.")
