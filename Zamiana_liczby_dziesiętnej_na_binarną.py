def dziesietna():

    print("Wybrano zamiane liczby dziesienej na binarna")
    def dziesietna_na_binarna(n):
        if n == 0:
            return "0"
        binarny = ""
        while n > 0:
            reszta = n % 2
            binarny = str(reszta) + binarny
            n //= 2
        return binarny

    liczba = int(input("Podaj liczbę całkowitą: "))
    print(dziesietna_na_binarna(liczba))
    input("Naciśnij Enter aby kontynuowac")
    
if __name__ == "__main__":
    dziesietna()