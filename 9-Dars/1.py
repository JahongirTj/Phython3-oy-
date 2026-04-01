# nono=[1,2,3]
# n=list(map(lambda x:x*3,nono))
# print(n)
#2
from functools import reduce
# raqamlar_yigindisi=[1,2,3]
# nono=reduce(lambda x,y:x+y,raqamlar_yigindisi[:3])
# print(nono)
#3
# raqamlar_yigindisi=4
# summa=reduce(lambda x,y:x+y,range(raqamlar_yigindisi+1)) 
# print(summa)
#4
# from random import randint
# n_tasodifiy_son=lambda n:randint(10**(n-1), (10**n) - 1)
# print(n_tasodifiy_son(2))
#5

# b=lambda n: [i for i in range(2, n) if n % i == 0]
# print(b(10))
