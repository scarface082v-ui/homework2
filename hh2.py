lst = [(10, 20, 40), (40, 50, 60), (70, 80, 90)]
lst1 = []
for i in lst:
    t = i[:-1] + (100,)
    lst1.append(t)
print(lst1)
