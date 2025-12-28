def wyraz():

    print("Wybrano odwracanie kolejnosci liter w wyrazie")
    def odwrocony_wyraz(wyraz):
        odwrocony_wyraz = ""
        for litera in wyraz:
            odwrocony_wyraz = litera + odwrocony_wyraz
        return odwrocony_wyraz

    wyraz = input("Podaj słowo w ktorym chcesz obrocic kolejnosc liter: ")
    print(odwrocony_wyraz(wyraz))
    input("Naciśnij Enter aby kontynuowac")
    
if __name__ == "__main__":
    wyraz()