#2.KORAK:FUNKCIJA KOJA PROVJERAVA JELI DATUM U DOBROME OBLIKU DD.MM.GGGG.
def je_li_datum_ispravan(datum_tekst):
    dijelovi=datum_tekst.split(".")
    if len(dijelovi)!=3:
        return False
    dan_str=dijelovi[0]
    mjesec_str=dijelovi[1]
    godina_str=dijelovi[2]
    if not dan_str.isdigit():
        return False
    if not mjesec_str.isdigit():
        return False
    if not godina_str.isdigit():
        return False
    if len(dan_str)!=2:
        return False
    if len(mjesec_str)!=2:
        return False
    if len(godina_str)!=4:
        return False
    dan=int(dan_str)
    mjesec=int(mjesec_str)
    godina=int(godina_str)
    if mjesec<1 or mjesec>12:
        return False
    if dan<1 or dan>31:
        return False
    if godina<0 or godina>9999:
        return False

    return True

# TEST, ispisuje True ili False ako je dobro ili nije, treba ispisati prema  ovo me što piše sa strane
#sam treba još dodat dio kao ak se unese tipa 32.12(datum ne postoji),
#bilo bi dobro da se ispiše nekakva greška 
print(je_li_datum_ispravan("16.12.2026"))  # True
print(je_li_datum_ispravan("01.01.2027"))  # True
print(je_li_datum_ispravan("25.12.2026"))  # True
print(je_li_datum_ispravan("16.12.2026"))

print(je_li_datum_ispravan("1.1.2027"))    # False
print(je_li_datum_ispravan("32.12.2026"))  # False
print(je_li_datum_ispravan("15.15.2026"))  # False
print(je_li_datum_ispravan("abc"))         # False
print(je_li_datum_ispravan("16/12/2026"))  # False
print(je_li_datum_ispravan("16.12.26"))    # False
