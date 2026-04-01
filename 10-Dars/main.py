from massiv import *


# sonlarni kiriting : 4 5 6 7
# royxat = [4,5,6,7]
sonlar=input("Probel bilan sonlardi kiritig").split()
sonlar=list(map(int,sonlar))
while True:
    print("\n=== Asosiy menyu ===")
    print("1. Toqlarni chiqarish")
    print("2. Juftlar soni")
    print("3. Maksimal qiymat")

    tanlov = input("Tanlovingizni kiriting: ")

    if tanlov == "1":
        print(toqsonlar(sonlar))
    elif tanlov == "2":
       print(juftsonlar(sonlar))
    elif tanlov=="3":
        print(maximum(sonlar))
    else:
        print("Noto‘g‘ri tanlov! Qayta urinib ko‘ring.")

    

