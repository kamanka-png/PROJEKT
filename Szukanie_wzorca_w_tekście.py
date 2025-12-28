def wzor():

    print("Wybrano wyszukiwanie wzorca w tekscie")
    tekst = input("Podaj tekst, w którym chcesz znaleźć wzorzec: ").lower()
    wzorzec = input("Podaj wzorzec, który chcesz znaleźć: ").lower()
 
    if wzorzec in tekst:
        print("Wzorzec jest w tekście.")
    else:
        print("Wzoru nie ma w tekście.")
    input("Naciśnij Enter aby kontynuowac")
        
if __name__ == "__main__":
    wzor()