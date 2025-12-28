def znak():

    print("Wybrano zliczanie wystapien podanego znaku w tekscie")
    def zlicz_wystapienia(tekst, znak):
        return tekst.count(znak)

    tekst = input("Podaj tekst, w jakim chcesz zliczyć wystąpienia: ")
    znak = input("Jaki znak chcesz zliczyć: ")

    print(zlicz_wystapienia(tekst, znak))
    input("Naciśnij Enter aby kontynuowac")
    
if __name__ == "__main__":
    znak()