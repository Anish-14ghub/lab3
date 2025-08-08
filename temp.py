l=[36.5, 37.0, 39.2, 35.6, 38.7]
l1=list(map(lambda x : (1.8*x)+32,l))
l2=list(filter(lambda x : x>100,l1))
print(l2)
