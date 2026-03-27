s = input("String kiriting: ")
list_uchun = []
for belgi in s:
    if belgi != " ":
        list_uchun.append(belgi)
natija = tuple(list_uchun)
print(natija)
