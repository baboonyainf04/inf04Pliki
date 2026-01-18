class Albumy: 
    def __init__(self, artysci, album, iloscPiosenek, rokWydania, iloscPobran):
        self.artysci = artysci
        self.album = album
        self.iloscPiosenek = iloscPiosenek
        self.rokWydania = rokWydania
        self.iloscPobran = iloscPobran

    def wypisz(self):
        return f"{self.artysci} \n{self.album} \n{self.rokWydania} \n{self.iloscPiosenek} \n{self.iloscPobran} \n"
def main():

    album1 = Albumy("Metallica", "abc", 2, 3, 3)
    album1.wypisz()
    dane = []
    albumyGotowe = []
    
    with open("Data.txt", "r", encoding="utf-8") as plik:
        for linia in plik:
            linia = linia.strip()
            if linia != "":
                dane.append(linia)
  
    for i in range(0,len(dane), 5):
        album1 = Albumy(dane[i], dane[i+1], dane[i+2], dane[i+3], dane[i+4])
        albumyGotowe.append(album1)
        
    for album in albumyGotowe:
        print(album.wypisz())
         
if __name__ == "__main__":
    main()