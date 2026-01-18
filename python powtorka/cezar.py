def main():
    tekst = str(input("Podaj tekst do zakodowania: "))
    klucz = int(input("Podaj klucz szyfru Cezara: "))
  
    print("zaszyfrowany tekst: ", "".join(cezar(tekst, klucz)))
    print(palindrom(tekst))

def cezar(tekst, klucz):
    szyfr = []
    for i in range(len(tekst)):
        szyfr.append(ord(tekst[i]) + klucz)
        if szyfr[i]> 122:
            szyfr[i] -= 26
        if szyfr[i] < 97:
            szyfr[i] += 26
        szyfr[i] = chr(szyfr[i])
    return szyfr

def palindrom(tekst):
    paliTab = []
    for i in range(len(tekst)):
        paliTab.append(tekst[len(tekst)-i-1])
    if tekst == "".join(paliTab):
        return True
    else: return False
    
if __name__ == "__main__":
    main()

    