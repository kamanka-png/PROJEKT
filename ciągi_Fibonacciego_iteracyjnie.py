def fibbo():
    
    def fibonacci_iteracyjnie(n):
        fib = [0, 1]
        for i in range(2, n):
            fib.append(fib[i - 1] + fib[i - 2]) 
        return fib[:n]

    print("Wybrano ciag Fibonacciego iteracyjnie")
    n = int(input("Podaj liczbę całkowitą: "))
    print(fibonacci_iteracyjnie(n))
    input("Naciśnij Enter aby kontynuowac")
 
if __name__ == "__main__":
    fibbo()