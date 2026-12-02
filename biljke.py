
with open ("biljke.txt","rt",encoding="utf-8") as ulazna:
    tekst=ulazna.readlines()

class Biljka:
    def __init__(self,naziv,zalijevanje_zimi,zalijevanje_ljeti,gnojenje,datum):
        self.naziv=naziv
        self.zalijevanje_zimi=zalijevanje_zimi
        self.zalijevanje_ljeti=zalijevanje_ljeti
        self.datum=datum
        
