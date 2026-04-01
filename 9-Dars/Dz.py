from functools import reduce

# 1.
nums1 = [1, 2, 3]
res1 = list(map(lambda x: x * 3, nums1))
print(f"1. 3ga ko'paytirish: {res1}")

# 2. 
l1, l2 = [1, 2, 3], [4, 5, 6]
res2 = list(map(lambda x, y: x + y, l1, l2))
print(f"2. Mos qo'shish: {res2}")

# 3. 
words1 = ["olma", "uzum", "banan", "shaftoli"]
res3 = list(map(lambda s: len(s), words1))
print(f"3. Uzunliklar: {res3}")

# 4. 
a, b, c = [1, 2, 3], [4, 5, 6], [7, 8, 9]
res4 = list(map(lambda x, y, z: x * y * z, a, b, c))
print(f"4. Uchta ro'yxat ko'paytmasi: {res4}")

# 5. 
rev_words = ["molas", "lug", "apmal", "hsoyuq"]
res5 = list(map(lambda s: s[::-1], rev_words))
print(f"5. To'g'rilangan so'zlar: {res5}")

# 6. 
nums2 = [1, 4, 2, 3, 5]
res6 = list(map(lambda x: x**2, nums2))
print(f"6. Kvadratlar: {res6}")

# 7. 
words2 = ["olma", "uzum", "banan", "shaftoli"]
res7 = list(filter(lambda s: len(s) == 5, words2))
print(f"7. Uzunligi 5 bo'lganlar: {res7}")

# 8. 
nums3 = [3, 7, 9, 14, 7]
res8 = list(filter(lambda x: x % 7 == 0, nums3))
print(f"8. 7ga bo'linadiganlar: {res8}")

# 9. 
nums4 = [121, 34, 565, 78]
res9 = list(filter(lambda n: str(n) == str(n)[::-1], nums4))
print(f"9. Palindromlar: {res9}")

# 10. 
target = "bca"
words3 = ["abc", "cba", "jkl"]
res10 = list(filter(lambda s: sorted(s) == sorted(target), words3))
print(f"10. Anagramlar: {res10}")

# 11. 
years = [2023, 2024, 2025]
res11 = list(filter(lambda y: (y % 4 == 0 and y % 100 != 0) or (y % 400 == 0), years))
print(f"11. Kabisa yillari: {res11}")

# 12. 
mixed = ["2w3e", "er4", "56%"]
res12 = list(map(lambda s: int("".join(filter(str.isdigit, s))), mixed))
print(f"12. Ajratilgan sonlar: {res12}")

# 13. 
nums5 = [2, 3, 4, 5, 6, 7, 8, 9, 10, 11]
is_prime = lambda n: n > 1 and all(n % i != 0 for i in range(2, int(n**0.5) + 1))
res13 = list(filter(is_prime, nums5))
print(f"13. Tub sonlar: {res13}")