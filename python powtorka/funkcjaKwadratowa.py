import math as m 
def main():
    zmienna_A = int(input("Podaj wartosc A: "))
    zmienna_B = int(input("Podaj wartosc B: "))
    zmienna_C = int(input("Podaj wartosc C: "))
    delcia = Delta(zmienna_A, zmienna_B, zmienna_C)
    w = MiejscaZerowe(delcia, zmienna_A, zmienna_B)

    if w is None: print(f"Delta wynosi: {delcia}, co oznacza brak miejsc zerowych")
    elif(len(w) == 2): print(f"Delta wynosi: {delcia} , A miejsca zerowe x1 = {w[0]} , x2= {w[1]}")
    else: print(f"Delta wynosi: {delcia} , A miejsca zerowe x0 = {w[0]}")
    
def Delta(Zmienna_A, Zmienna_B, Zmienna_C):
    delta = (Zmienna_B*Zmienna_B) - 4*(Zmienna_A)*(Zmienna_C)
    return delta

def MiejscaZerowe(delta, zmienna_A, zmienna_B):
    if(delta>0):
        x1 = (((zmienna_B) * -1) + m.sqrt(delta) )/ 2*zmienna_A
        x2 = (((zmienna_B) * -1) - m.sqrt(delta) )/ 2*zmienna_A
        return [x1,x2]
    if(delta == 0):
        x0 = ((zmienna_B) * -1) / 2*zmienna_A
        return [x0]
    if(delta < 0):
        return None   
if __name__ == "__main__":
    main()