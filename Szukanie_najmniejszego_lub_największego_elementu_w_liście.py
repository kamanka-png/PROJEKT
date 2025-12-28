def element():

       print("Wybrano wyszukiwanie najmniejszej i nawiekszej liczby w pliku")
       with open("liczby.txt", "r") as file:
              content = file.readlines()

       min_number = float('inf')
       max_number = float('-inf')
       min_line = -1
       max_line = -1

       for index, line in enumerate(content):
              number = int(line.strip())
              if number < min_number:
                     min_number = number
                     min_line = index + 1 
              if number > max_number:
                     max_number = number
                     max_line = index + 1

       print(f"{min_line}, {max_line}")
       input("Naciśnij Enter aby kontynuowac")
       
if __name__ == "__main__":
    element()