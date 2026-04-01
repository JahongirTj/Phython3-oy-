# students = {"Ali": 85, "Vali": 90, "Hasan": 78, "Husan": 88}
# search_name = "Vali"
# print(f"{search_name} Bahosi: {students[search_name]}")
#2
# products = {"olma": 15000, "banan": 18000, "uzum": 22000}
# search_product = "banan"
# print(f"{search_product} Narhi:  {products[search_product]}")
#3
# contacts = {"Ali": "+998901234567", "Vali": "+998911112233"}
# search_name = "Ali"
# print(f"{search_name} Ning raqami: {contacts[search_name]}")
#4
# cars = {"Malibu": 2020, "Captiva": 2018, "Nexia": 2015}
# search_car = "Captiva"
# print(f"{search_car} {cars[search_car]}-yilda ishlab chikarilgan")
#5
# currency_rates = {"USD": 11650, "EUR": 12500, "RUB": 150}
# search_currency = "USD"
# print(f"1-{search_currency} {currency_rates[search_currency]} sumga teng")
#6
# employees = {"Anvar": "Dasturchi", "Madina": "HR", "Rustam": "Menejer"}
# search_employee = "Madina"
# print(f"{search_employee}-Lavozimi {employees[search_employee]}")
#7
# books = {"Harry Potter": "J.K. Rowling", "1984": "George Orwell", "Dunyo ishlari": "O'tkir Hoshimov"}
# search_book = "1984"
# print(f"{search_book}:Muallifi: {books[search_book]}")
#8
# weather = {"1-fevral": -2, "2-fevral": 0, "3-fevral": 3}
# search_date = "2-fevral"
# print(f"{search_date}-Kuni harorat: {weather[search_date]}°C")
#9
# courses = {"Python": 250000, "C++": 300000, "Java": 280000}
# search_course = "Python"
# print(f"{search_course}-Kursi narhi{courses[search_course]}-som")
#10
# teams = {"Brazil": 1, "Argentina": 2, "France": 3}
# search_team = "Argentina"
# print(f"{search_team} FIFA reytingi:{teams[search_team]}")
#1

print("--- Задача 1 ---")
students = {"Ali": 85, "Vali": 90, "Hasan": 78, "Husan": 88, "Anvar": 92, "Madina": 95}


st_list = []
for name, score in students.items():
    st_list.append([name, score])


n = len(st_list)
for i in range(n):
    for j in range(0, n - i - 1):
        if st_list[j][1] < st_list[j + 1][1]: # Если следующий больше, меняем местами
            st_list[j], st_list[j + 1] = st_list[j + 1], st_list[j]

print("Top 3 talaba:")
for i in range(3):
    print(f"{i+1}. {st_list[i][0]} - {st_list[i][1]}")



print("\n--- Задача 2 ---")
products = {"olma": 15000, "banan": 18000, "uzum": 22000, "nok": 17000}
cart = {"olma": 2, "banan": 1, "nok": 3}

total_sum = 0
for item in cart:
    count = cart[item]
    price = products[item]
    total_sum += price * count

print(f"Umumiy narx: {total_sum} so'm")



print("\n--- Задача 3 ---")
salaries = {"Ali": 5000000, "Vali": 5500000, "Hasan": 6200000, "Madina": 4900000, "Rustam": 5800000}

total_salaries = 0
count = 0
for s in salaries.values():
    total_salaries += s
    count += 1

avg = total_salaries / count
print(f"O'rtacha ish haqi: {int(avg)} so'm")



print("\n--- Задача 4 ---")
book_stats = {"Ali": 7, "Vali": 5, "Hasan": 12, "Madina": 9, "Husan": 6}

max_books = -1
top_reader = ""

for name, count in book_stats.items():
    if count > max_books:
        max_books = count
        top_reader = name

print(f"Eng ko'p kitob o'qigan: {top_reader} ({max_books} ta kitob)")



print("\n--- Задача 5 ---")
teams = {"Real Madrid": "Vinicius Jr.", "Barcelona": "Pedri", "Manchester City": "Erling Haaland"}
search_team = "Manchester City"

if search_team in teams:
    print(f"{search_team} jamoasining eng yaxshi o'yinchisi: {teams[search_team]}")



print("\n--- Задача 6 ---")
staff = {"Dasturchi": 7000000, "Menejer": 8500000, "HR": 6000000}

for pos, sal in staff.items():
    bonus = int(sal * 0.1)
    print(f"{pos} bonusi: {bonus} so'm")



print("\n--- Задача 7 ---")
stock = {"olma": 10, "banan": 0, "uzum": 5, "nok": 0, "shaftoli": 3}

empty_items = ""
for item, count in stock.items():
    if count == 0:
        if empty_items == "":
            empty_items += item
        else:
            empty_items += ", " + item

print(f"Tugagan mahsulotlar: {empty_items}")



print("\n--- Задача 8 ---")
movies = {"Titanic": 195, "Avatar": 162, "Interstellar": 169, "The Irishman": 209}

longest_time = 0
longest_name = ""

for name, time in movies.items():
    if time > longest_time:
        longest_time = time
        longest_name = name

print(f"Eng uzoq davom etgan kino: {longest_name} ({longest_time} daqiqa)")



print("\n--- Задача 9 ---")
grades = {
    "Ali": {"Matematika": 85, "Fizika": 90, "Ingliz tili": 78},
    "Vali": {"Matematika": 88, "Fizika": 85, "Ingliz tili": 82},
    "Hasan": {"Matematika": 92, "Fizika": 80, "Ingliz tili": 85}
}

subjects = ["Matematika", "Fizika", "Ingliz tili"]

for sub in subjects:
    best_score = -1
    best_stud = ""
    for stud in grades:
        score = grades[stud][sub]
        if score > best_score:
            best_score = score
            best_stud = stud
    print(f"{sub} bo'yicha eng yuqori ball: {best_stud} ({best_score})")


print("\n--- Задача 10 ---")
resignations = [2020, 2021, 2020, 2019, 2021, 2021, 2020, 2019, 2020, 2021, 2019]

counts = {}
for y in resignations:
    if y in counts:
        counts[y] += 1
    else:
        counts[y] = 1

max_res = 0
best_year = 0
for year, c in counts.items():
    if c > max_res:
        max_res = c
        best_year = year

print(f"Eng ko'p xodim ketgan yil: {best_year} ({max_res} ta)")