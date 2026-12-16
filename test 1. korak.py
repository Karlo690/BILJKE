from datetime import datetime
import csv

def dohvati_danasnji_datum():
    sada=datetime.now()
    dan=sada.day
    mjesec=sada.month
    godina=sada.year

    dan_tekst=str(dan)
    if dan<10:
        dan_tekst="0"+dan_tekst

    mjesec_tekst=str(mjesec)
    if mjesec<10:
        mjesec_tekst="0"+mjesec_tekst

    godina_tekst=str(godina)
    datum_tekst=dan_tekst+"."+mjesec_tekst+"."+godina_tekst

    return datum_tekst

# TEST
datum = dohvati_danasnji_datum()
print("Današnji datum je:", datum)
