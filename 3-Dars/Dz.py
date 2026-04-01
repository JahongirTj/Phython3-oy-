# k=input("Son kiritin") birinchisi
# print(k==k[::-1])
#2
# a=int(input("Raqam, kiriting: "))
# print(0)
# for i in range(1,a+1):
#     if i%3==0 and i%5==0:
#         print("FizzBuzz ")
#     elif i%5==0:
#         print("Buzz ")
#     elif i%3==0:
#         print("Fizz")
#     else:
#         print(i)    
#3
# k=input("Son kiritin: ") 
# print(k[::-1])
#4
# a=input("Son kiriting: ")
# b=c=0
# for i in a:
#     b=int(i)+b
# if b>=10:
#     a=0
#     for i in str(b):
#         c=int(i)+c
# if int(a)>0:
#     print(b)
# else:
#     print(c)
#5
n = 5 
a, b = 1, 1

for i in range(n - 1):
    a, b = b, a + b

print(f"Вариантов подняться на {n} ступенек:", b)

n = 19  

while n != 1 and n != 4:
   
    total = 0
    for digit in str(n):
        total += int(digit) ** 2
    n = total

if n == 1:
    print("True — Число счастливое!")
else:
    print("False — Попали в цикл, не повезло.")