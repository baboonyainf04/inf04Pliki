def main(): 
    pesel = list(input("Podaj numer pesel: "))
    print(f"Plec to : {sprawedzPlec(pesel)}")
    if(sumaKontrolna(pesel) == int(pesel[10])):print("Poprawny pesel")
    else:print("Pesel niepoprawny")
        
def sprawedzPlec(pesel): 
    if (int(pesel[9]) % 2) == 0 :return "K"
    else: return "M" 

def sumaKontrolna(pesel): 
    S=0
    R=0
    S += int(pesel[0]) * 1
    S += int(pesel[1]) * 3
    S += int(pesel[2]) * 7
    S += int(pesel[3]) * 9
    S += int(pesel[4]) * 1
    S += int(pesel[5]) * 3
    S += int(pesel[6]) * 7
    S += int(pesel[7]) * 9
    S += int(pesel[8]) * 1
    S += int(pesel[9]) * 3
    M = S % 10   
    if M == 0: R=0 
    else: R = 10 - M  
    return R
    
if __name__ == "__main__":
    main()