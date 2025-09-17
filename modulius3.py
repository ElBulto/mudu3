import random


Height = float(input("hur lång är du? "))
if Height >= 140:
    print("du får åka ")
elif Height <= 140:
    print("du får inte åka månster ")

try:
    name = input("vad hetter du? ")
    age = int(input("hur gammal är du? "))
    print("Hej", name ,"som är", age,"år gammal, välkommen")

except:
    print("Du måste skriva en sifta som ålder")

try:
    weight = float(input("Vad är din vikt i kg? "))
    Height = float(input("Hur lång är du i cm? "))

    Bmi = weight / (Height ** 2)
    print("du har", Bmi , "Bmi")
except:
    print("Du måste skriva sifror på din längd och vikt")

try:
    r = float(input("skriv in radien från en cirkel: "))
    area = 3.14 * r * r
    print("arean av på cirken är =",area,)
except:
    print("Du måske skriva en sifra på radien")

dice = random.randint(1,6)

try:
    times = int(input("hur många tärningar vill du kasta?"))
    for i in range(times):
        print(i + 1,"Tärning =",random.randint(1,6))
except:
    print("du behöver skriva ett heltal")