import random as ran
def main():
    ilosc = int(input("Podaj ilosc losowan: "))
    w = losowanie(ilosc)
    for i in range(ilosc):
        print(f"Losowanie {i+1}: {' '.join(map(str, w[i]))}")

    powtorzenia = zliczanie(w)
    for i in range(1,50):
        if powtorzenia[i] != 0:
            print(f"Liczba {i} Powtorzyla sie: {powtorzenia[i]} Razy")

def losowanie(ilosc):
    losowania = []
    for i in range(ilosc):
        losowania.append(ran.sample(range(1,50), 6)) 
    return losowania

def zliczanie(liczby):
    zliczanie = [0] * 50
    for i in range(len(liczby)):
        for j in range(len(liczby[i])):
            zliczanie[liczby[i][j]] += 1
    return zliczanie
if __name__ == "__main__":
    main()