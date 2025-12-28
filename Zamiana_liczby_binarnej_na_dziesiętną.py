def binarna():

    print("Wybrano zamiane liczby binarnej na dziesietna")
    def binarna_na_dziesietna(b):
        bid = 0
        pot = 0
        if b == 0:
            return 0
        else:
            L = len(b)
            for i in range(L,0,-1):
                bid = 2 ** pot *int(b[i-1]) + bid
                pot = pot +1
                
            return int(bid)

    b = input("Podaj liczbę w forme binarnej: ")
    print("Liczba w formie dziesiętnej: ",binarna_na_dziesietna(b))
    input("Naciśnij Enter aby kontynuowac")
    
if __name__ == "__main__":
    binarna()