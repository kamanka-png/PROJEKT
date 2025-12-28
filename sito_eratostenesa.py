def sito():

    print("Wybrano Sito Eratostenesa")
    n=int(input("Podaj liczbe całkowita: "))
    def sitoEratostenesa(n):
        if n < 2:
            return []
        sito = [True] * (n+1)

        sito[0], sito[1] = False, False

        for i in range(2, n+1):
            if sito[1]:
                j=i+i
                while j<= n:
                    sito[j] = False
                    j+=i
        return sito

    sitoWynik=sitoEratostenesa(n)

    for i in range(len(sitoWynik)):
        if sitoWynik[i]:
            print(i)
    input("Naciśnij Enter aby kontynuowac")

if __name__ == "__main__":
    sito()