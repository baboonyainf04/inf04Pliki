import random as r
class liczby:
    def __init__(self, rozmiar):
        self.__elementy = rozmiar
        self.__listaLiczb = []
        for _ in range(rozmiar):
            self.__listaLiczb.append(r.randint(1, 1000))

    def wypisz(self):
        for i in range(self.__elementy):
            print(f"{i}: {self.__listaLiczb[i]}")

    def wyszukiwanie(self, argument):
        for i in range(self.__elementy):
            if self.__listaLiczb[i] == argument:
                return i
        return -1    
        
    def nieparzyste(self):
        ilosc = 0
        print("Liczby nieparzyste: ")
        for i in range(self.__elementy):
            if self.__listaLiczb[i] % 2 != 0:
                print(self.__listaLiczb[i])
                ilosc += 1
        return ilosc
            
    def srednia(self):
        suma =0
        for i in range(self.__elementy):
            suma += self.__listaLiczb[i]
        return suma/self.__elementy

def main():
    l = liczby(25)
    l.wypisz()
    tempWyszukiwanie = l.wyszukiwanie(5)
    if(tempWyszukiwanie != -1): print(f"Szukana liczba jest na indeksie nr: {tempWyszukiwanie}")
    print(f"ilosc licz nieparzystych: {l.nieparzyste()}")
    print(f"Srednia wsyztskich elementow: {l.srednia()}")
if __name__ == "__main__":
    main()