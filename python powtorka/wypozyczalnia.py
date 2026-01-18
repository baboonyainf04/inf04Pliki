class film:
    def __init__(self):
        self._Tytul = ""
        self._LiczbaWypozyczen = 0

    def tytulSet(self, x):
        self._Tytul = x

    def tytulGet(self):
        return self._Tytul
    
    def LiczbaWGet(self):
        return self._LiczbaWypozyczen

    def Inkrement(self):
        self._LiczbaWypozyczen += 1

    def wypisz(self):
        print(f"{self._Tytul}, {self._LiczbaWypozyczen}")

def main():
    f = film()

    f.tytulSet("Matrix")
    f.wypisz()
    f.tytulSet("Dzumandzi")
    f.Inkrement()
    f.wypisz()
if __name__ == "__main__":
    main()