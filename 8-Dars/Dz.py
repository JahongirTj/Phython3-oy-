
import random

# 1. tortburchak_yasa 
def tortburchak_yasa(m, n):
    for i in range(m):
        print("* " * n)

# 2. raqamlar_yigindisi
def raqamlar_yigindisi(royxat, n):
    yigindi = 0
    for i in range(n):
        yigindi += royxat[i]
    return yigindi

# 3. raqamgacha_yigindi
def raqamgacha_yigindi(son):
    yigindi = 0
    for i in range(son + 1):
        yigindi += i
    return yigindi

# 4. n_tasodifiy_son
def n_tasodifiy_son(n):
    boshlanish = 10 ** (n - 1)
    tugash = (10 ** n) - 1
    if n == 1:
        boshlanish = 0
    return random.randint(boshlanish, tugash)

# 5. faktorlar (простые делители, как в примере 10 -> [2, 5])
def faktorlar(son):
    natija = []
    d = 2
    while d * d <= son:
        if son % d == 0:
            natija.append(d)
            son //= d
        else:
            d += 1
    if son > 1:
        natija.append(son)
    return natija

# 6. musbat sonlarni ajratish
def musbat_sonlar(royxat):
    yangi_royxat = []
    for son in royxat:
        if son > 0:
            yangi_royxat.append(son)
    return yangi_royxat

# 7. dictionary qiymatlarini katta harfga
def katta_harf_dict(dict_obj):
    yangi_dict = {}
    for kalit, qiymat in dict_obj.items():
        yangi_dict[kalit] = qiymat.upper()
    return yangi_dict

# 8. ikkita listdan dict
def listdan_dictga(list1, list2):
    yangi_dict = {}
    for i in range(len(list1)):
        yangi_dict[list1[i]] = list2[i]
    return yangi_dict

# 9. listdagi eng katta qiymat
def eng_katta_qiymat(royxat):
    eng_katta = royxat[0]
    for son in royxat:
        if son > eng_katta:
            eng_katta = son
    return eng_katta

# 10. to'rtburchak perimetri va yuzasi (tuple)
def tortburchak_olchamlari(en, boy):
    perimetr = 2 * (en + boy)
    yuza = en * boy
    return (perimetr, yuza)

# 11. raqamli_ildizi
def raqamli_ildizi(n):
    while n > 9:
        yigindi = 0
        n_str = str(n)
        for raqam in n_str:
            yigindi += int(raqam)
        n = yigindi
    return n

# 12. satrlar_farqi
def satrlar_farqi(satr1, satr2):
    min_uzunlik = min(len(satr1), len(satr2))
    for i in range(min_uzunlik):
        if satr1[i] != satr2[i]:
            return i
    if len(satr1) != len(satr2):
        return min_uzunlik
    return -1

# 13. binom koeffitsienti
def factorial(n):
    if n == 0 or n == 1:
        return 1
    res = 1
    for i in range(2, n + 1):
        res *= i
    return res

def binom(n, k):
    return factorial(n) // (factorial(k) * factorial(n - k))

# 14. eng_yaqin_son
def eng_yaqin_son(L, n):
    eng_yaqin = -float('inf')
    for son in L:
        if son <= n and son > eng_yaqin:
            eng_yaqin = son
    return eng_yaqin

# 15. birxil_harflar
def birxil_harflar(s1, s2):
    sanoq = 0
    min_uzunlik = min(len(s1), len(s2))
    for i in range(min_uzunlik):
        if s1[i] == s2[i]:
            sanoq += 1
    return sanoq

# 16. findall
def findall(satr, belgi):
    indekslar = []
    for i in range(len(satr)):
        if satr[i] == belgi:
            indekslar.append(i)
    return indekslar

# 17. kabisa_yilimi
def kabisa_yilimi(yil):
    if (yil % 4 == 0 and yil % 100 != 0) or (yil % 400 == 0):
        return True
    return False

# 18. oyda_kun
def oyda_kun(yil, oy):
    kunlar = [0, 31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
    if oy == 2 and kabisa_yilimi(yil):
        return 29
    return kunlar[oy]

# 19. yilda_kun
def yilda_kun(yil, oy, kun):
    jami_kun = 0
    for o in range(1, oy):
        jami_kun += oyda_kun(yil, o)
    jami_kun += kun
    return jami_kun

# 20. *args o'rtacha qiymat
def ortacha_qiymat(*args):
    if len(args) == 0:
        return 0
    yigindi = 0
    for son in args:
        yigindi += son
    return yigindi / len(args)

# 21. **kwargs chegirma
def hisoblash(**kwargs):
    if 'umumiy' in kwargs and 'chegirma' in kwargs:
        return kwargs['umumiy'] - kwargs['chegirma']
    elif 'umumiy' in kwargs:
        return kwargs['umumiy']
    return 0

# 22. setlar yig'indisi
def setlar_yigindisi(set1, set2):
    umumiy_qism = set1.intersection(set2)
    yigindi = 0
    for son in umumiy_qism:
        yigindi += son
    return yigindi

# 23. Ichma ich listdan dictionary
def list_to_dict_maxsus(royxat):
    natija = {}
    for element in royxat:
        natija[element[0]] = [element[1], element[2]]
    return natija

# 24. Toq o'sish, juft kamayish
def tartiblash_maxsus(royxat):
    toqlar = []
    juftlar = []
    for son in royxat:
        if son % 2 != 0:
            toqlar.append(son)
        else:
            juftlar.append(son)
    
    toqlar.sort()
    juftlar.sort(reverse=True)
    
    natija = []
    toq_index = 0
    juft_index = 0
    for son in royxat:
        if son % 2 != 0:
            natija.append(toqlar[toq_index])
            toq_index += 1
        else:
            natija.append(juftlar[juft_index])
            juft_index += 1
    return natija

# 25. Yosh 18> va moshina >1
def insonlarni_saralash(royxat):
    for odam in royxat:
        if odam["age"] > 18 and odam["cars"] > 1:
            print(odam)

# 26. Tuple yig'indisi
def tuple_yigindisi(royxat):
    natija = []
    for tup in royxat:
        yig = 0
        for son in tup:
            yig += son
        natija.append(yig)
    return natija

# 27. 1-raqami juft bo'lganlar
def birinchi_raqam_juft(royxat):
    natija = []
    for son in royxat:
        birinchi_raqam = int(str(abs(son))[0])
        if birinchi_raqam % 2 == 0:
            natija.append(son)
    return natija

# 28. Eng katta son yasash
def eng_katta_son_yasa(royxat):
    satrlar = []
    for son in royxat:
        satrlar.append(str(son))
    satrlar.sort(reverse=True)
    natija = ""
    for s in satrlar:
        natija += s
    return int(natija)

# 29. Faqat 1 marta kelgan elementlar soni 
def bir_marta_takrorlangan(royxat):
    sanoq = 0
    for son in royxat:
        if royxat.count(son) == 1:
            sanoq += 1
    if sanoq == 0:
        return -1
    return sanoq

# 30. isAnagram
def isAnagram(soz1, soz2):
    return sorted(list(soz1)) == sorted(list(soz2))

# 31. 4 xonali son qismlari yig'indisi
def qismlar_yigindisi(son):
    satr = str(son)
    birinchi = int(satr[0]) + int(satr[1])
    ikkinchi = int(satr[2]) + int(satr[3])
    return f"{birinchi},{ikkinchi}"

# 32. Yig'indisi 0 bo'lgan 3 ta element
def uchta_nol(royxat):
    natija = []
    n = len(royxat)
    for i in range(n - 2):
        for j in range(i + 1, n - 1):
            for k in range(j + 1, n):
                if royxat[i] + royxat[j] + royxat[k] == 0:
                    qism = sorted([royxat[i], royxat[j], royxat[k]])
                    if qism not in natija:
                        natija.append(qism)
    return natija

# 33. Ildiz topish kutubxonasiz
def ildiz(n):
    i = 1
    while i * i <= n:
        if i * i == n:
            return i
        i += 1
    return -1

# 34. Xonalar yoyilmasi 

def yoyilma(son):
    satr = str(son)
    uzunlik = len(satr)
    natija = []
    for i in range(uzunlik):
        raqam = satr[i]
        if raqam != '0':
            natija.append(raqam + '0' * (uzunlik - i - 1))
    return "+".join(natija)

# 35. Dict juft toq o'rnini almashtirish
def almashtir_dict(dict_obj):
    kalitlar = list(dict_obj.keys())
    qiymatlar = list(dict_obj.values())
    yangi_dict = {}
    for i in range(0, len(kalitlar) - 1, 2):
        yangi_dict[kalitlar[i]] = qiymatlar[i+1]
        yangi_dict[kalitlar[i+1]] = qiymatlar[i]
    if len(kalitlar) % 2 != 0:
        yangi_dict[kalitlar[-1]] = qiymatlar[-1]
    return yangi_dict

# 36. Censor so'zlar
def senzor(gap):
    taqiq = ["salom", "eshmat", "toshmat", "dunyo", "noutbuk"]
    sozlar = gap.split()
    natija = []
    for soz in sozlar:
        toza_soz = soz.lower().replace("'", "").replace(",", "")
        if toza_soz in taqiq:
            natija.append("*" * len(soz))
        else:
            natija.append(soz)
    return " ".join(natija)

# 37. reversed N
def reversed_funksiya(N):
    for i in range(N, 0, -1):
        print(i, end=" ")
    print()

# 38. Ildizsiz 
def ildiz_1(n):
    i = 1
    while i * i <= n:
        if i * i == n:
            return i
        i += 1
    return 1

# 39. Son qoshish
def qoshib_chiq(katta, kichik):
    satr = str(katta)
    natija = ""
    for raqam in satr:
        yangi = int(raqam) + kichik
        natija += str(yangi)
    return int(natija)

# 40. Yonma yon bir xil
def yonmayon(n):
    satr = str(n)
    max_count = 1
    max_raqam = ""
    joriy_count = 1
    
    for i in range(1, len(satr)):
        if satr[i] == satr[i-1]:
            joriy_count += 1
        else:
            if joriy_count > max_count:
                max_count = joriy_count
                max_raqam = satr[i-1]
            joriy_count = 1
            
    if joriy_count > max_count:
        max_count = joriy_count
        max_raqam = satr[-1]
        
    if max_count > 1:
        print(f"{max_raqam} soni {max_count} marta")
    else:
        print("Yo'q")

# 41. Juft to'g'ri, toq teskari
def juft_toq_tartib(N):
    for i in range(2, N + 1, 2):
        print(i, end=" ")
    print()
    start = N if N % 2 != 0 else N - 1
    for i in range(start, 0, -2):
        print(i, end=" ")
    print()

# 42. Katta haqiqiy son
def eng_kattasi(a, b):
    if a > b:
        return a
    return b

# 43. Katta harf tekshirish
def is_upper_char(belgi):
    if belgi >= 'A' and belgi <= 'Z':
        return 1
    return 0

# 44. n dan keyingi m-tubson
def tubmi(son):
    if son < 2: return False
    for i in range(2, int(son**0.5) + 1):
        if son % i == 0: return False
    return True

def keyingi_tub(n, m):
    sanoq = 0
    joriy = n + 1
    while True:
        if tubmi(joriy):
            sanoq += 1
            if sanoq == m:
                return joriy
        joriy += 1

# 45. max va min qaysi biri oldin
def max_min_oldin(royxat):
    max_el = max(royxat)
    min_el = min(royxat)
    if royxat.index(max_el) < royxat.index(min_el):
        print("max mindan oldin kelyapti")
    else:
        print("min maxdan oldin kelyapti")

# 46. Raqamlarni harfg
def raqam_harf(son):
    satr = str(son)
    natija = ""
    for raqam in satr:
        if raqam != '0':
            natija += chr(64 + int(raqam)) 
    return natija

# 47. Maxsus massiv
def is_maxsus(royxat):
    for i in range(len(royxat)):
        if i % 2 == 0 and royxat[i] % 2 != 0:
            return False
        if i % 2 != 0 and royxat[i] % 2 == 0:
            return False
    return True

# 48. Min dan oldin nechta son
def min_oldin(royxat):
    min_el = min(royxat)
    ind = royxat.index(min_el)
    print(f"mindan oldin {ind}ta son bor")

# 49. Max va min orasida nechta
def max_min_orasi(royxat):
    max_i = royxat.index(max(royxat))
    min_i = royxat.index(min(royxat))
    masofa = abs(max_i - min_i) - 1
    print(f"max va min orasida {masofa}ta son bor")

# 50. Ikkinchi eng kichik qiymat
def ikkinchi_min(royxat):
    toza = list(set(royxat))
    toza.sort()
    return toza[1]

# 51. Ikkilik sanoq sistemasi
def ikkilik(son):
    natija = ""
    while son > 0:
        natija = str(son % 2) + natija
        son //= 2
    return natija




# 52. Tuple juft sonlar yig'indisi
def rec_tuple_juft(tup, ind=0):
    if ind == len(tup):
        return 0
    qosh = tup[ind] if tup[ind] % 2 == 0 else 0
    return qosh + rec_tuple_juft(tup, ind + 1)

# 53. Toqlarni to'g'ri tartibda (1 dan N gacha)
def rec_toqlar(n, joriy=1):
    if joriy > n:
        return
    if joriy % 2 != 0:
        print(joriy, end=" ")
    rec_toqlar(n, joriy + 1)

# 54. Juftlarni teskari tartibda
def rec_juftlar_teskari(n):
    if n < 2:
        return
    if n % 2 == 0:
        print(n, end=" ")
    rec_juftlar_teskari(n - 1)

# 55. Raqamlar teskari tartibda
def rec_teskari_raqam(son):
    if son < 10:
        print(son, end=" ")
        return
    print(son % 10, end=" ")
    rec_teskari_raqam(son // 10)

# 56. Raqamlar yig'indisi
def sumDigit(son):
    if son == 0:
        return 0
    return (son % 10) + sumDigit(son // 10)

# 57. Necha xonali
def xonalar_soni(son):
    if son < 10:
        return 1
    return 1 + xonalar_soni(son // 10)

# 58. Qoldiqni topish (+ va - orqali)
def qoldiq(a, b):
    if a < b:
        return a
    return qoldiq(a - b, b)

# 59-60. 
def rec_pow(asos, daraja):
    if daraja == 0:
        return 1
    return asos * rec_pow(asos, daraja - 1)

# 61. String teskari
def rec_teskari_str(satr):
    if len(satr) == 0:
        return ""
    return satr[-1] + rec_teskari_str(satr[:-1])

# 62. Ko'paytirish (+ orqali)
def kopaytirish(a, b):
    if b == 0:
        return 0
    return a + kopaytirish(a, b - 1)

# 63. Fibonacci maxsus
def rec_fib(f0, f1, n):
    if n == 0: return f0
    if n == 1: return f1
    return rec_fib(f1, f0 + f1, n - 1)

# 64. Harf z gacha
def harflar_z(harf):
    if harf > 'z':
        return
    print(harf, end=" ")
    harflar_z(chr(ord(harf) + 1))

# 65. a dan b gacha (a <= b)
def a_dan_b_gacha(a, b):
    if a > b:
        return
    print(a, end=" ")
    a_dan_b_gacha(a + 1, b)

# 66. a dan b gacha (a >= b)
def a_dan_b_gacha_teskari(a, b):
    if a < b:
        return
    print(a, end=" ")
    a_dan_b_gacha_teskari(a - 1, b)

# 67. EKUB (НОД)
def ekub(a, b):
    if b == 0:
        return a
    return ekub(b, a % b)

# 68. Tub son tekshirish
def rec_tubmi(son, i=2):
    if son <= 2:
        return 1 if son == 2 else 0
    if son % i == 0:
        return 0
    if i * i > son:
        return 1
    return rec_tubmi(son, i + 1)

# 68 (b). EKUK (НОК)
def ekuk(a, b, joriy=None):
    if joriy is None:
        joriy = max(a, b)
    if joriy % a == 0 and joriy % b == 0:
        return joriy
    return ekuk(a, b, joriy + max(a, b))




# 69. Ikkita sondan kattasi
kattasi = lambda x, y: x if x > y else y

# 70. Tuple o'rtacha qiymati
ortacha_lambda = lambda tup: sum(tup) / len(tup)

# 71. Tuple 2-qiymati bo'yicha tartiblash
tartibla_tuple = lambda royxat: sorted(royxat, key=lambda x: x[1])

# 72. 3 ga ko'paytirish
kopaytir_3 = lambda x: x * 3

# 73. 2 ga ko'paytirish
kopaytir_2 = lambda x: x * 2

# 74. Kubga oshirish
kub = lambda x: x ** 3

# 75. 
tugashi = lambda soz, harf: soz.endswith(harf)

# 76
sana_dict = lambda s: {"yil": int(s.split('-')[0]), "oy": int(s.split('-')[1]), "kun": int(s.split('-')[2])}

# 77.
is_son = lambda s: s.isdigit()

# 78
teskari_royxat = lambda lst: lst[::-1]

# 79
uzunlik_6 = lambda s: len(s) == 6

# 80
is_palindrom = lambda n: str(n) == str(n)[::-1]

# 81
is_anagram_lambda = lambda s1, s2: sorted(s1) == sorted(s2)

# 82
faqat_raqamlar = lambda s: int("".join([belgi for belgi in s if belgi.isdigit()]))

# 83
is_kabisa = lambda y: y % 4 == 0 and (y % 100 != 0 or y % 400 == 0)

# 84
tartibla_bal = lambda lst: sorted(lst, key=lambda x: x[1])

# 85
tartibla_model = lambda lst: sorted(lst, key=lambda x: x['model'])

# 86
kesishma = lambda l1, l2: list(set(l1) & set(l2))

# 87
juft_toq_sanoq = lambda lst: (sum(1 for x in lst if x % 2 == 0), sum(1 for x in lst if x % 2 != 0))