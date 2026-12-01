l_1 = [2, 3, 5, 7, 8, 10]
l_2 = [1, 5, 9, 11]
l_3 = []

i = 0
j = 0
while i < len(l_1) and j < len(l_2):
    if l_1[i] < l_2[j]:
        l_3.append(l_1[i])
        i += 1
    else:
        l_3.append(l_2[j])
        j += 1

l_3.extend(l_1[i:])
l_3.extend(l_2[j:])
print(l_3)  # [1, 2, 3, 5, 5, 7, 8, 9, 10, 11]