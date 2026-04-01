def toqsonlar(sonlar):
    v=[]
    for i in sonlar:
        if i%2==1:
           v.append(i)
    return v
def juftsonlar(sonlar):
    v=0
    for i in sonlar:
        if i%2==0:
           v+=1
    return v 
def maximum(sonlar):
    max=sonlar[0]
    for i in sonlar:
        if i>max:
            max=i
    return max
    