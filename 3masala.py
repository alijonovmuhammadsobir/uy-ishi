a = int(input("a = "))
b = int(input("b = "))
sonlar = [ ]
for i in range(a, b):
    if i % 2 == 0:
        sonlar.append(i)
print(sonlar)
