# --- Masala 1: 
lst = [1, 2, 33, 5, 6, 7, 7]
n = 8
for i in range(len(lst)):
    for j in range(i + 1, len(lst)):
        if lst[i] + lst[j] == n:
            print(f"M1: {i}, {j}")

# --- Masala 2: 
lst2 = [1, 4, 6, 8]
res2 = []
for x in lst2:
    res2.append(x * 2)
print(f"M2: {res2}")

# --- Masala 3:
lst3 = [(10, 20, 40), (40, 50, 60), (70, 80, 90)]
res3 = []
for t in lst3:
   
    new_t = (t[0], t[1], 100)
    res3.append(new_t)
print(f"M3: {res3}")

# --- Masala 4:
lst4 = [(), (), ('',), (), ('a', 'b'), (), ('a', 'b', 'c'), (), ('d',)]
res4 = []
for t in lst4:
    if t != (): 
        res4.append(t)
print(f"M4: {res4}")

# --- Masala 5:
lst5 = [('item1', '12.20'), ('item2', '15.10'), ('item3', '24.5')]

for i in range(len(lst5)):
    for j in range(len(lst5) - 1):
        if float(lst5[j][1]) < float(lst5[j+1][1]): 
            lst5[j], lst5[j+1] = lst5[j+1], lst5[j]
print(f"M5: {lst5}")

# --- Masala 6: 
s6 = "python 3.0"
res6 = ()
for char in s6:
    res6 += (char,) # Склеиваем кортежи
print(f"M6: {res6}")

# --- Masala 7: 
lst7 = [1, 2, 3, 4]
prefix = "emp"
res7 = []
for x in lst7:
    res7.append(prefix + str(x))
print(f"M7: {res7}")

# --- Masala 8: 
gap8 = "salom aziz qalaysan"
words = gap8.split() 
for i in range(len(words)):
    for j in range(len(words) - 1):
        if len(words[j]) > len(words[j+1]): 
            words[j], words[j+1] = words[j+1], words[j]
print(f"M8: {words}")

# --- Masala 9:
lst9 = [12, 'salom', 4.5, 'dunyo', True]
res9 = []
for x in lst9:
    if type(x) == str: 
        res9.append(x)

for i in range(len(res9)):
    for j in range(len(res9) - 1):
        if res9[j] > res9[j+1]:
            res9[j], res9[j+1] = res9[j+1], res9[j]
print(f"M9: {res9}")


t10 = (-3, 5, 0, 9, -1, 4)
res10 = ()
for x in t10:
    if x > 0:
        res10 += (x,)
print(f"M10: {res10}")


lst11 = ['salom', 23, 'dunyo', 5, 100, 'python']
strings = []
numbers = []
for x in lst11:
    if type(x) == str:
        strings.append(x)
    else:
        numbers.append(x)

for i in range(len(strings)):
    for j in range(len(strings) - 1):
        if strings[j] > strings[j+1]:
            strings[j], strings[j+1] = strings[j+1], strings[j]

for i in range(len(numbers)):
    for j in range(len(numbers) - 1):
        if numbers[j] < numbers[j+1]:
            numbers[j], numbers[j+1] = numbers[j+1], numbers[j]
print(f"M11: strings = {strings}, numbers = {numbers}")

# --- Masala 12: 
lst12 = [(3, 10), (1, 20), (2, 30)]
for i in range(len(lst12)):
    for j in range(len(lst12) - 1):
        if lst12[j][0] > lst12[j+1][0]:
            lst12[j], lst12[j+1] = lst12[j+1], lst12[j]
print(f"M12: {lst12}")

# --- Masala 13: Квадраты чисел ---
lst13 = [1, 2, 3, 4]
res13 = []
for x in lst13:
    res13.append(x * x)
print(f"M13: {res13}")

# --- Masala 14:
lst14 = ['python', 'java', 'javascript', 'c++']
res14 = []
for s in lst14:
    
    word = s[0].upper() + s[1:]
    res14.append(word)
print(f"M14: {res14}")