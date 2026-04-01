# from functools import reduce
# a = ['web', 'development', 'with', 'python']
# b = map(lambda x: x.title(), a)
# f = reduce(lambda x, y: x+" "+y, b)
# print(f)
def chek_aiogram(world1,world2):
    a,b=0,0
    for i in world1:
        a+=1
        for j in world2:
            b+=1
            if i==j:
                pass
            else:
                print("Eq")
                return
    if a==b:
        print("anagram")




r1="listen"
q2="silent"
chek_aiogram(r1,q2)