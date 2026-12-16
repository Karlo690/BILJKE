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

#TEST
broj = unesi_broj("Unesi broj veći od nule: ")
print("Uspješno unesen broj:", broj)

#vraća sve dobro i za -5, abc, 0,
