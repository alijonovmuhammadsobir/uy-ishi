data = [[1,2,3], [4,5,6], [10,11,12], [7,8,9]]

eng_katta_list = data[0]
max_summa = 0

for son in data[0]:
    max_summa += son
for ichki_list in data:
    hozirgi_summa = 0
    for son in ichki_list:
        hozirgi_summa += son
    
    if hozirgi_summa > max_summa:
        max_summa = hozirgi_summa
        eng_katta_list = ichki_list

print(eng_katta_list)
