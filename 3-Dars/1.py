# son = 1020003
# teskari = 0
# daraja = 1
# while son != 0:
#     if son%10:
#         teskari = teskari + (son % 10)  * daraja 
#         daraja *= 10 
#     son //= 10 
# print(teskari)

# a=5
# b=8
# print(a+b%2!=0)
# print(a%2==1 and b%2==0 or a%2==0 and b%2==1)
# max="A"
# if max.isalpha():
#     if max in "euioa":
#         print("Unli")
#     else:
#         print("Unli emas")  
# else:
#     print("Harf ")
# son=len(input("Son kiritin: "))
# print(f"{son} Honalik son")
son=6
max=0
for i in range(1,son):
    if son%i==0:
        max=i+max
if son==max:
    print("Mukammal son")
else:
    print("Mukammal son emas")