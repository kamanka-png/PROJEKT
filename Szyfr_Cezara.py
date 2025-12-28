def cezar():

    print("Wybrano Szyfr Cezara")
    def szyfr_cezara(tekst, n):
        alfabet = "abcdefghijklmnopqrstuvwxyz"
        wynik = ""

        for znak in tekst:
            if znak in alfabet:
                i = alfabet.index(znak)
                wynik += alfabet[(i + n) % 26]
            else:
                wynik += znak

        return wynik


    tekst = input("Podaj tekst (małe litery): ")
    n = int(input("Podaj przesunięcie: "))

    print("Zaszyfrowany tekst: ", szyfr_cezara(tekst, n))
    input("Naciśnij Enter aby kontynuowac")
    
if __name__ == "__main__":
    cezar()