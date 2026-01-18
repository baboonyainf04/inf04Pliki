def main():
    adresipv4 = str(input("Podaj adres IP: "))

    print(sprawdzanie(adresipv4))
    print("Dotted Binary: " +".".join(ipBinary(adresipv4)))
    print("32-bit Binary: " +"".join(ipBinary(adresipv4)))

def sprawdzanie(ip):
    TempIP = []
    TempIP = ip.split(".")
    if len(TempIP) == 4:
        for i in range(len(TempIP)):
            if TempIP[i] == "":
                return False
            else:
                if TempIP[i].isdigit() and int(TempIP[i]) >= 0 and int(TempIP[i]) <= 255:
                    TempIP[i] = int(TempIP[i])
                else: return False
    else: return False
    return True

def ipBinary(ip):
    TempIp = []
    TempIp = ip.split(".")
    out = []
    for i in TempIp:
        out.append(f"{int(i):08b}")
    return out
    
if __name__ == "__main__":
    main()