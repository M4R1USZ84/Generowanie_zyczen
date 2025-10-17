print()
print("Generowanie kartki urodzinowej")
print()
imie_odbiorcy = input("Cześć podaj imię odbiorcy: ")
rok_urodzenia = int(input("Podaj rok urodzenia: "))
spersonalizowana_wiadomość = input("Podaj spersonalizowaną wiadomość dla odbiorcy: ")
imie_nadawcy = input("Podaj swoje imie: ")
import datetime
aktualny_rok = datetime.date.today().year
wiek = aktualny_rok - rok_urodzenia
print()
print()
print(f"""{imie_odbiorcy} wszystkiego najlepszego z okazji {wiek} urodzin!
{spersonalizowana_wiadomość}
{imie_nadawcy}
""")