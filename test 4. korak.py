from datetime import datetime
import csv



class Biljka:
    def __init__(self,naziv,zalijevanje_zimi,zalijevanje_ljeti,gnojenje,datum):
        self.naziv=naziv
        self.zalijevanje_zimi=int(zalijevanje_zimi)
        self.zalijevanje_ljeti=int(zalijevanje_ljeti)
        self.gnojenje=int(gnojenje)
        self.datum=datum


#PROGRAM OTVARA DATOTETKU I PRETVARA GA U LISTU OBJEKTA BILJAKA, ZNAČI KAO REZULTAT IZLAZI LISTA SA POPISOM SVIH BILJAKA
def lista_biljaka():  
    biljke=[]   
    try: 
        with open ("biljke.csv","r",encoding="utf-8") as ulazna:
            biljke_csv = csv.DictReader(ulazna)

            for row in biljke_csv:
                naziv=row["Naziv"].strip()
                zima=row["frekvencijaZ"].strip()
                ljeto=row["frekvencijaL"].strip()
                gnojenje=row["frekvencijaG"].strip()
                datum=row["datum"].strip()

                if (naziv !=""and je_li_broj_ispravan(zima) and je_li_broj_ispravan(ljeto) and je_li_broj_ispravan(gnojenje) and je_li_datum_ispravan(datum)):
                    biljka=Biljka(naziv,zima,ljeto,gnojenje,datum)
                    biljke.append(biljka)

                else:
                    print("Neipravan zapis: ",naziv)
    except FileNotFoundError:
        print("Nije pronađena datoteka biljke.csv")
    except KeyError as greska:
        print("Nedostaje stupac u datoteci: ",greska)
    
    return biljke
    


def je_li_broj_ispravan(unos):
    unos=unos.strip()
    if unos.isdigit():
        broj=int(unos)
        if broj>0:
            return True
    return False
    
#OVO BI BIO SAD OVAJ DIO KOJI SE TIČE OVOG ZADNJEG DIJELA ZNAČI  UNIJET NOVE I STARE BILJKE OD OPCIONALNOG DATUMA
#1.KORAK: LISTA BILJKE NA POČETKU.MI JOS NEMAMO DATOTEKU PA CE BITI PRAZNA LISTA .SVAKA BILJKA CE BITI KAO NEKI PODSKUP U KOJEM CE BITI SADRŽAVANI ATRIBUTI BILJKE.
#datum oblika DD.MM.GGGG.
#funkcija koja vraća današnji datum u tome obliku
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
#KORAK3:FUNKCIJA ZA SIGURSN UNOS BROJA VEĆEGA OD NULE.
def unesi_broj(poruka):
    while True:
        unos=input(poruka)
        unos=unos.strip()
        if unos.isdigit():
            broj=int(unos)
            if broj>0:
                return broj
        print("Ovdje moramo unijesti ispravan broj koji je veci od nule.")

#KORAK4:FUNKCIJA ZA UNOS DATUMA PO VOLJI.
def unesi_datum():
    while True:
        print("Upisi neki datum nebitno je.")
        unos=input()
        unos=unos.strip()
        if unos=="":
            danas=dohvati_danasnji_datum()#ovo pziv one metode odozgora
            print("Koristi se današnji datum:"+danas)
            return danas
        tocno=je_li_datum_ispravan(unos)
        if tocno:
            return unos
        print("Datum ovdje onda nije u dobrom obliku.")

#TEST
datum = unesi_datum()
print("Uneseni datum je:", datum)

#neda se upisati datum

