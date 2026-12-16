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
#je_li_datum_ispravan(datum)): tu se treba dodati funkcija za provjeru isto kao što jei za
                    #def je_li_broj_ispravan(unos):
                        #unos=unos.strip()
                        #if unos.isdigit():
                            #broj=int(unos)
                            #if broj>0:
                                #return True
                            #return False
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
