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

#TEST
biljke = []
ispisi_sve_biljke(biljke)

#nemamo listu pa ne ispisuje ništa 
