
set1 = {1, 2, 3, 4, 5, 6}
set2 = {4, 5, 6, 7, 8, 9}

umumiy_yigindi = 0
faqat_set1_yigindi = 0

for x in set1:
    if x in set2:
        umumiy_yigindi += x
    else:
        faqat_set1_yigindi += x

print("1-masala:", umumiy_yigindi - faqat_set1_yigindi)


set1 = {'olma', 'anor', 'youtube', 'instagram', 'gilos'}
set2 = {'youtube', 'gilos', 'anor', 'BMW', 'Tesla', 'Nissan'}
set3 = {'gilos', 'olma', 'instagram', 'Tesla', 'Nissan'}

for x in set1:
    if x in set2: 
        if x not in set3: 
            print("2-masala natijasi:", x)


set1 = {4, 5, 6, 7, 8, 9}
set2 = {5, 6, 7, 10, 11}

umumiy = 0
farqli = 0


for x in set1:
    if x in set2:
        umumiy += x
    else:
        farqli += x


for x in set2:
    if x not in set1:
        farqli += x

print("3-masala:", farqli - umumiy)


set1 = {"Artel", "Alif", "Yandex", "Google", "Meta"}
set2 = {"Google", "Apple", "Amazon", "Meta"}
set3 = {"Alibaba", "Uzum", "Meta", "Google", "Amazon"}

print("4-vazifa:")

for x in set1:
    if x in set2 and x in set3:
        print("Umumiy:", x)

for x in set1:
    if x not in set2 and x not in set3:
        print("Faqat birda:", x)


set1 = {2, 3, 4, 5, 6}
set2 = {4, 5, 6, 7, 8, 9}
yigindi = 0

for x in set1:
    if x not in set2:
        yigindi += x
for x in set2:
    if x not in set1:
        yigindi += x
print("5-vazifa:", yigindi)

set1 = {100, 20, 45, 80, 70, 50}
set2 = {30, 55, 70, 60, 32, 100}

umumiy_sonlar = []
for x in set1:
    if x >= 60 and x in set2:
        umumiy_sonlar.append(x)

o_rta_qiymat = sum(umumiy_sonlar) / len(umumiy_sonlar)
print("6-masala:", o_rta_qiymat)


nums1 = [1, 2, 3]
nums2 = [2, 4, 6]

list1 = []
for x in nums1:
    if x not in nums2 and x not in list1:
        list1.append(x)

list2 = []
for x in nums2:
    if x not in nums1 and x not in list2:
        list2.append(x)

print("8-masala:", [list1, list2])


list_old = [1, 2, 2, 3, 4, 4, 5]
yangi_list = []
for x in list_old:
    if x not in yangi_list:
        yangi_list.append(x)
print("10-masala:", yangi_list)