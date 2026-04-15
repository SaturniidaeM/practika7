sp = "67", "44", "9", "13", "90", "67"
spr = []
for i in range(len(sp)):
    if sp[i] in sp[i+1:] and sp[i] not in spr:
        spr.append(sp[i])
if spr:
    print('Повторяющиеся элементы: ', spr)
else:
    print('Повторяющихся элементов нет')
