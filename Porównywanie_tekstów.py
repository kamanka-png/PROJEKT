def tekst():

    print("Wybrano porownywanie tekstow")
    n = input ("podaj wzorzec piewszy: ")
    m = input ("podaj wzorzec drugi: ")
    if n==m:
        print("true")
    else:
        print("false")
    input("Naciśnij Enter aby kontynuowac")
        
if __name__ == "__main__":
    tekst()