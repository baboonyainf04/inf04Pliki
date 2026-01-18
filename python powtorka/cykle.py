import math as m 
def main():
    a = int(input("Co ile odbywa sie zdarzenie A: "))
    b = int(input("Co ile odbywa sie zdarzenie B: "))
    print(NWD(a,b))
    print(int(NWW(a,b)))

def NWW(a,b):
    w = (a*b)/NWD(a,b)
    return w

def NWD(a,b):
    while a != b:
        if a > b: a -= b 
        else:  b-=a
    return a
if __name__ == "__main__":
    main()
    