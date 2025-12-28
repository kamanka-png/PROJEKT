def fibbo2():

    def fibonacci_rekurencyjnie(n):
        if n <= 1:
            return n
        else:
            return fibonacci_rekurencyjnie(n-1) + fibonacci_rekurencyjnie(n-2)

    print("Wybrano ciag Fibonacciego rekurencyjnie")
    n=int(input("Podaj liczbę całkowitą"))
    for i in range(n):
        print(fibonacci_rekurencyjnie(i))
    input("Naciśnij Enter aby kontynuowac")
        
if __name__ == "__main__":
    fibbo2()