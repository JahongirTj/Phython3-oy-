d = [
 {
   "name": "Todd", "phone": "555-1414", 
   "email": "[todd@mail.net](mailto:todd@mail.net)",
 },
 {
   "name": "Helga","phone": "555-1618",
   "email": "[helga@mail.net](mailto:helga@mail.net)",
 },
 {
   "name": "Princess", "phone": "555-3141", 
   "email": ""
 },
  {
    "name": "LJ", "phone": "555-2718", 
    "email": "[lj@mail.net](mailto:lj@mail.net)"
  },
]

# 1. Yuqoridagi ko'rinishda dict berilgan. Telefon raqami 8 bilan tugaydigan barcha foydalanuvchilar chiqsin.

# Out: Helga (555-1618), LJ (555-2718)
for i in d:
     a=i["phone"]
     if a[-1]=="8":
          print(i["name"],end="")
          print(i["phone"])