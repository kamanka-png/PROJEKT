def silnia2():

    print("Wybrano obliczanie silni rekurencyjnie")
    n = int(input("Z jakiej liczby chcesz obliczyc silnię: "))

    def silnia_reku(n):
        if n == 0 or n == 1:
            return 1
        else:
            return n * silnia_reku(n - 1)

    print(silnia_reku(n))
    input("Naciśnij Enter aby kontynuowac")
    
if __name__ == "__main__":
    silnia2()