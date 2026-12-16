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
#KORAK 5.FUNCKIJA KOJA CE NAM ISPISATI SVE BILJKE U NASOJ LISTI(DATOTECI):
def ispisi_sve_biljke(ispisi):
    print("")
    print("---POPIS BILJAKA---")#ovo je neki univerzalni ispsi u printu da nam bude kao zaglavlje uredno kada cemo uci u datoteku
    broj_biljaka=len(biljke)
    if broj_biljaka==0:
        print("Nema nijedne biljke u listi.")
        return
    i=0 #pomocna varijabla
    while i<broj_biljaka:
        biljka=biljke[i]
        redni_broj=i+1
        naziv=biljka["naziv"]
        ljeto=biljka["zalijevanje_ljeto"]#sada tu vec polako dodajemo osnovne atribute za biljku
        zima=biljka["zalijevanje_zima"]
        gnojidba=biljka["gnojidba"]
        datum=biljka["datum"]

        print(str(redni_broj)+"."+naziv)#ovo sad naznam kak. nes sam zamislio al cu vjv brisat
        print("Zalijevanje ljeti:svakih"+str(ljeto)+"dana")
        print("Zalijevanje zimi:svakih"+str(zima)+"dana")
        print("Gnojenje:svakih"+str(gnojidba)+"dana")
        print("Datum:"+datum)
        i=i+1
#KORAK 6:sad bi ovo trebalo valjda bit kao dodavanje nove biljke u listu to je kao onaj moji dio a klara ce negdje unutar svoje stavit
def dodaj_biljku(biljke):
    print("")
    print("--NOVA BILJKA--")#ovo je sam radi dizajna , ima u udzbeniku ponesto od toga 
    while True:
        naziv=input("Unesi naziv biljke:")
        naziv=naziv.strip()#da ga razdvoji
        if naziv!="":#to je dsad klasicna probvra
            break
        print("Mora se nes ispisat bezveze.")
    ljeto=unesi_broj("Svakih koliko dana se zalijeva ljeti?")
    zima=unesi_broj("Svakih  koliko dana se zalijeva sad ide zimi.")
    gnojidba=unesi_broj("Svakih koliko dana je gnojidba?")
    datum=unesi_datum()
    #e sad ide nes kaj bi trebalo definirat bas kad on unese novu biljku nezz
    nova_biljka=[]
    nova_biljka=[]
    nova_biljka["zalijevanje_ljeti"]=ljeto
    nova_biljka=["zalijevanje_zimi"]=zima
    nova_biljka=["gnojidba"]=gnojidba
    nova_biljka=["datum"]=datum
    nova_biljka.append
    print("Nova biljka je:"+naziv)
#korak 7:sad je ovo onda brisanje po volji odabrane biljke iz liste
    
        


    

biljke = lista_biljaka()
ispisi_sve_biljke(biljke)
dodaj_biljku(biljke)
ispisi_sve_biljke(biljke)



#ispis u datoteku otprilike, nije još gotovo
def izradi_dokument(naziv_biljke,raspored):
    naziv_datoteke=naziv_biljke+".txt"

    with open(naziv_datoteke,'w',encoding='utf-8') as izlazna:
        izlazna.write(naziv_biljke.upper())
        izlazna.write("RASPORED NJEGE BILJKE:\n\n")

        if len(raspored)==0:
            izlazna.write("Nema planiranih zalijevanja i gnojenja.\n")
        else:
            for stavka in raspored:
                izlazna.write("[]"+stavka["datum"]+"-")
                izlazna.write(stavka["aktivnost"]+"\n")
    #Dokument je izrađen
