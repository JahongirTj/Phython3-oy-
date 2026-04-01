# ocean_creatures = [
#     {"tur": "Moviy kit", "vazni": "190 tonna"},
#     {"tur": "Oq akula", "vazni": "2 tonna"}
# ]
# for it in ocean_creatures:
#     print(f"{it["tur"]} {it["vazni"]}")
# print(ocean_creatures[0]["tur"])

# def raqamgacha_yigindi(son:int):
#     a=0
#     b=0
#     while son!=a:
#         a+=1
#         b+=a
#     return b
# print(raqamgacha_yigindi(4))
# def raqamgacha_yigindi(son:int):
#     a=0
#     b=0
#     for a in range(son+1):
#         b+=a
#     return b
# print(raqamgacha_yigindi(4))
# from random import randint
# def daraja(son:int):
#     return randint(10**(son-1),10**son - 1)
    
# print(daraja(int(input("Son kiriting: "))))
# def f(son:int):
#     if int(son)<=0:
#         return
#     print(int(son%10))
#     f(son/10)
# f(1234)
# t=(1,2,3,4,5)
# b=lambda a:sum(a)/len(a)
# print(b(t))
#lst = [(2, 5, "1210"), (1, 2, "210"), (4, 4, "150"), (2, 3, "640"), (2, 1, "710")]

# for j in range(len(lst)-1):
#     for i in range(len(lst)-1):
#         if lst[i][1] > lst[i+1][1]:
#             lst[i], lst[i+1] = lst[i+1], lst[i]


# lst.sort(key=lambda value: value[2])
# print(lst)
#  
# sozlar = ["olma", "apelsin", "banan", "gilos", "rezavor"]
# nono = {}
# for i in sozlar:
#     a = i[-1] 
#     if a not in nono:
#         nono[a] = [] 
    
#     nono[a].append(i)
# print(nono)