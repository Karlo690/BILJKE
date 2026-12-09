import csv
from datetime import datetime

class Biljka:
    def __init__(self, naziv, zalijevanje_zimi, zalijevanje_ljeti, gnojenje, datum):
        self.naziv = naziv
        self.zalijevanje_zimi = zalijevanje_zimi
        self.zalijevanje_ljeti = zalijevanje_ljeti
        self.gnojenje = gnojenje
        self.datum = datum

#PROGRAM OTVARA DATOTETKU I PRETVARA GA U LISTU OBJEKTA BILJAKA, ZNAČI KAO REZULTAT IZLAZI LISTA SA POPISOM SVIH BILJAKA
def lista_biljaka():    
    with open ("biljke.csv","rt",encoding="utf-8") as ulazna:
        biljke=[] 
        biljke_csv = csv.reader(ulazna, quotechar= "|", quoting=csv.QUOTE_MINIMAL )

        for row in biljke_csv:
            if je_li_datum_ispravan(row[4]) and unesi_broj(row[1]) and unesi_broj(row[2]) and unesi_broj(row[3]):
                biljka=Biljka(row[0],row[1],row[2],row[3],row[4])
                biljke.append(biljka)    
        return biljke
#Test
biljke = lista_biljaka()

print("Popis biljaka:")
for biljka in biljke:
    print("Naziv:", biljka.naziv)
    print("Zalijevanje zimi:", biljka.zalijevanje_zimi)
    print("Zalijevanje ljeti:", biljka.zalijevanje_ljeti)
    print("Gnojenje:", biljka.gnojenje)
    print("Datum:", biljka.datum)
    
