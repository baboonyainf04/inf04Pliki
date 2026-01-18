import random
import math as m

def main(): 
    
    lista = random.sample(range(0,10), 5)
    listaSito = [True] * 101
    listaSito = Sito(listaSito)
    for i in range(len(listaSito)):
        if(listaSito[i] == True):
            print(i)
        #random.sample((zakes_start, zakres_koniec), ilosc losowanian)
    print(lista)
    print(BubbleSort(lista))

def BubbleSort(lista):
    pomoc =0
    for i in range(len(lista)):
        for j in range(len(lista)-i-1):
            if(lista[j] > lista[j+1]):
                pomoc = lista[j]
                lista[j] = lista[j+1]
                lista[j+1] = pomoc
    return lista

def Sito(listaSito):
    n = len(listaSito)
    listaSito[0] = False
    listaSito[1] = False
    for i in range(2, int(m.sqrt(n)) + 1):
        if listaSito[i] == True:   #to mi chat podpowiedzial ale bez tego tez dziala na podanym zakresie 
            for x in range(i*i, n, i): #i*i bo ma zaczynac od np 4 a nie 2 co jest l. pierwsza
                listaSito[x] = False
    return listaSito

if __name__ == "__main__":
    main()