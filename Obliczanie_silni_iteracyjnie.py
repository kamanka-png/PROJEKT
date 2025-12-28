def silnia1():

    print("Wybrano obliczanie silni iteracyjnie")
    try:
        n = int(input("Z jakiej liczby chcesz obliczyc silnię: "))
    except ValueError:
        print("To nie jest liczba")

    def silnia_iter(n):
        if n < 0:
            return "Silnia nie jest zdefiniowana dla liczb ujemnych."
        elif n == 0:
            return 1
        else:
            wynik = 1
        for i in range(1, n + 1):
            wynik *= i
        return wynik
    print(f"Wynik: {silnia_iter(n)}")
    input("Naciśnij Enter aby kontynuowac")

if __name__ == "__main__":
    silnia1()