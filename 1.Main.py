import sito_eratostenesa
import ciągi_Fibonacciego_iteracyjnie
import ciągi_Fibonacciego_rekurencyjnie
import Obliczanie_silni_iteracyjnie
import Obliczanie_silni_rekuracynie
import Rozkład_na_czynniki_pierwsze
import Zamiana_liczby_dziesiętnej_na_binarną
import Zamiana_liczby_binarnej_na_dziesiętną
import Szukanie_najmniejszego_lub_największego_elementu_w_liście
import Porównywanie_tekstów
import Odwracanie_kolejności_liter_w_wyrazie
import Zliczanie_wystąpień_podanego_znaku_w_tekście
import Szukanie_wzorca_w_tekście
import Szyfr_Cezara


def main():
    while True:
        print("=== BIBLIOTEKA PROGRAMÓW W PYTHONIE ===")
        print("1 - sito_eratostenesa")
        print("2 - ciągi_Fibonacciego_iteracyjnie")
        print("3 - ciągi_Fibonacciego_rekurencyjnie")
        print("4 - Obliczanie_silni_iteracyjnie")
        print("5 - Obliczanie_silni_rekuracynie")
        print("6 - Rozkład_na_czynniki_pierwsze")
        print("7 - Zamiana_liczby_dziesiętnej_na_binarną")
        print("8 - Zamiana_liczby_binarnej_na_dziesiętną")
        print("9 - Szukanie_najmniejszego_lub_największego_elementu_w_liście")
        print("10 - Porównywanie_tekstów")
        print("11 - Odwracanie_kolejności_liter_w_wyrazie")
        print("12 - Zliczanie_wystąpień_podanego_znaku_w_tekście")
        print("13 - Szukanie_wzorca_w_tekście")
        print("14 - Szyfr_Cezara")
        print("0 - Wyjście")

        try: 
            wybor = int(input("Wybierz opcję: "))
        except ValueError:
            print ("Podaj poprawny numer!")
            continue

        if wybor == 1:
            sito_eratostenesa.sito()
        elif wybor == 2:
            ciągi_Fibonacciego_iteracyjnie.fibbo()
        elif wybor == 3:
            ciągi_Fibonacciego_rekurencyjnie.fibbo2()
        elif wybor == 4:
            Obliczanie_silni_iteracyjnie.silnia1()
        elif wybor == 5:
            Obliczanie_silni_rekuracynie.silnia2()
        elif wybor == 6:
            Rozkład_na_czynniki_pierwsze.czynnik()
        elif wybor == 7:
            Zamiana_liczby_dziesiętnej_na_binarną.dziesietna()
        elif wybor == 8:
            Zamiana_liczby_binarnej_na_dziesiętną.binarna()
        elif wybor == 9:
            Szukanie_najmniejszego_lub_największego_elementu_w_liście.element()
        elif wybor == 10:
            Porównywanie_tekstów.tekst()
        elif wybor == 11:
            Odwracanie_kolejności_liter_w_wyrazie.wyraz()
        elif wybor == 12:
            Zliczanie_wystąpień_podanego_znaku_w_tekście.znak()
        elif wybor == 13:
            Szukanie_wzorca_w_tekście.wzor()
        elif wybor == 14:
            Szyfr_Cezara.cezar()
        elif wybor == 0:
            print("Koniec programu. Szczęśliwego nowego roku i do widzenia")
            break
        else:
            print("Nie ma takiej opcji!")

if __name__ == "__main__":
    main()