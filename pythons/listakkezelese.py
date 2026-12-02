import random

adatok = [1,2,3,4,5,6,7,8,9,10]
szamlalo = 0
while szamlalo < len(adatok):
    print(f"{adatok[szamlalo]}", end=" ")
    szamlalo += 1


szamlalo = 0
while szamlalo < len(adatok):
    print(f"adatok[{szamlalo}]: {adatok[szamlalo]:>3}")
    szamlalo += 1
print()
print("Összérték: ", sum(adatok))

osszesen = 0
szamlalo = 0
while szamlalo < len(adatok):
    osszesen += adatok[szamlalo]
    szamlalo += 1
print()
print("Összérték: ", osszesen)
atlag = osszesen / len(adatok)
print("Átlag: ", atlag)


szamlalo = 0
atlagfelettiek = 0
while szamlalo < len(adatok):
    if adatok[szamlalo] > atlag:
        atlagfelettiek += 1
    szamlalo += 1
print()
print("Átlagfelettiek száma: ", atlagfelettiek, "db")

#Formázások!!! Pl. 3 tizedes, {atlag:.3f}
#max, min, sum függvények vannak, átlaghoz nincs, max. statisztikai!


szamlalo = 1
max_ertek = adatok[0]
max_pozicio = 0
while szamlalo < len(adatok):
    if adatok[szamlalo] > max_ertek:
        max_ertek = adatok[szamlalo]
        max_pozicio = szamlalo
    szamlalo += 1
print()
print(f"A legnagyobb elem: {max_ertek}, mely sorban: {max_pozicio+1}. helyen van.")


szamlalo = 1
max_pozicio = 0
while szamlalo < len(adatok):
    if adatok[szamlalo] > adatok[max_pozicio]:
        max_pozicio = szamlalo
    szamlalo += 1
print()
print(f"A legnagyobb elem: {adatok[max_pozicio]}, mely sorban: {max_pozicio+1}. helyen van.")


elemek_szama = 7
adatok = []
szamlalo = 0
while szamlalo < elemek_szama:
    adatok.append(random.randint(-200, 200))
    szamlalo += 1
print()
print(f"Adatok listája: {adatok}")


szamlalo = 1
max_pozicio = 0
while szamlalo < len(adatok):
    if adatok[szamlalo] > adatok[max_pozicio]:
        max_pozicio = szamlalo
    szamlalo += 1
print()
print()
print(f"A legnagyobb elem: {adatok[max_pozicio]}, mely sorban: {max_pozicio+1}. helyen van.")


osszesen = 0
szamlalo = 0
while szamlalo < len(adatok):
    osszesen += adatok[szamlalo]
    szamlalo += 1
print()
print("Összérték: ", osszesen)
atlag = osszesen / len(adatok)
print()
print(f"Átlag: {atlag:.1f}")

#HF metódusokba szervezés (v2)
#tiszta, minden ott történik; vagy visszaadja a tömböt (listát) és/vagy a kiírást,
# bejövő tömb paraméterrel, vagy anélkül

adatok=[]
def feltoltes (adatok):
    szamlalo = 0
    elemek_szama = 7
    while szamlalo < elemek_szama:
        adatok.append(random.randint(-200, 200))
        szamlalo += 1

feltoltes(adatok)
print()
print(adatok)









