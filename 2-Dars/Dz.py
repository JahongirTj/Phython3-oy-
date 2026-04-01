# MB=int(input("Hajmini kiritin: "))
# Mb=int(input("Tezligini kiritin: "))
# print(f" Sikunta yuklanadi"int((MB*8)/Mb))
# 2
# son=int(input())
# yuzlik = son // 100
# onlik = son // 10 % 10
# birlik = son % 10
# print(f"Javobi: {yuzlik+onlik+birlik} {son}")
#3
# s=25_000*int(input("Soch olasizmi?\n1.Ha\n0.Yo'q\n"))
# so=10_000*int(input("Soqol olasizmi?\n1.Ha\n0.Yo'q\n"))
# print(f"Sizda :{s+so}")
#4
# a=input()
# print(f"@{a.lower()}")
#5
# a=40_000*int(input("Nechi kishi silar?: "))
# print(f"Jamiy: {a}\n Har bittasiga 40 ming so`mndan")
#6
# a=input("Ismingidi kiritin")
# print(a[0],a[-1])
#7
# ism = input("Ismingizni kiriting: ")
# parol_qismi = ism[:2] + ism[-2:]
# natija = parol_qismi * 3
# print(natija)
#8
# kitob = input("Kitob nomini kiriting: ")
# print(kitob.title().center(30))
#9
# sms = input("SMS matnini kiriting: ")
# print(f"SMS uzunligi: {len(sms)} ta belgi")
#10
# harf = input("Bitta harf kiriting: ")
# kod = ord(harf)
# yangi_kod = kod + 3
# print(f"Kod: {kod} → {yangi_kod} → {chr(yangi_kod)}")
#11
# soz = input("So'z kiriting: ")
# print(soz[::-1])
#12
# parol = input("Parol kiriting: ")
# uzunlik = len(parol)
# holat = uzunlik >= 8 # Shartda 8 dan uzun bo'lsa deyilgan, lekin misolda 8 bo'lsa ham True berilgan
# print(f"Parol uzunligi: {uzunlik} belgi — {holat}")
#13
# raqam = input("Telefon raqamini kiriting (+998-90-123-45-67): ")
# tozalangan = raqam.replace("+", "").replace("-", "")
# print(tozalangan)
#14
# matn = input("Matn kiriting: ")
# print(f"Faqat harfmi? {matn.isalpha()}")
# print(f"Faqat raqammi? {matn.isdigit()}")
# print(f"Harf+raqammi? {matn.isalnum()}")
#15
# ism = input("3 ta harfli ism kiriting: ")
# h1, h2, h3 = ism[0], ism[1], ism[2]

# k1, k2, k3 = ord(h1), ord(h2), ord(h3)

# print(f"{h1} → {k1}")
# print(f"{h2} → {k2}")
# print(f"{h3} → {k3}")
# print(f"Jami: {k1 + k2 + k3}")