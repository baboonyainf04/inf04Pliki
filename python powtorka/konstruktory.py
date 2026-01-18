class osoba:
    liczbaInstancji = 0
    def __init__(self, id=0, imie=""):
        self.__id = id
        self.__imie = imie
        osoba.liczbaInstancji += 1
    @classmethod
    def kopiujacy(cls, inna_osoba):
        return cls(inna_osoba.__id, inna_osoba.__imie)
    
    def wypisz(self, argument):
        if self.__imie == "":
            print("Brak danych")
        else:
            print(f"Cześć {argument}, mam na imię {self.__imie}")
def main():
    print(f"Liczba zarejestrowanych osób to: {osoba.liczbaInstancji}")
    o1 = osoba(1, "Adam")
    o2 = osoba()
    o3 = osoba.kopiujacy(o1)

    o1.wypisz("Jan")
    o2.wypisz("Jan")
    o3.wypisz("Jan")

    print(f"Liczba zarejestrowanych osób to: {osoba.liczbaInstancji}")

if __name__ == "__main__":
    main()