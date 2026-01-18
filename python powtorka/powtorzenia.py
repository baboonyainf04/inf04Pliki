import random as rnd
def main():
    liczby = []
    for _ in range(100):
        liczby.append(rnd.randint(0,101))
    w = powtorzenia(liczby)
    for i in range(len(w)): 
        if(w[i] != 0 ):
            print(f"Liczba {i} zostala wylosowana {w[i]} razy ")

def powtorzenia(liczby):
    powtorzeniaLista = [0] * 102
    for i in range(len(liczby)):
        powtorzeniaLista[liczby[i]] += 1
    return powtorzeniaLista

if __name__ == "__main__": 
    main()