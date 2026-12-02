n = 5
a = []

for i in range(n):
    a.append(int(input(f"a[{i}] = ")))

s = 0
for i in range(n):
    if a[i] < 0:
        
        s += a[i]       
print("Сума від'ємних елементів:", s)

for j in range(n - 1):
    min_i = j                    
    for i in range(j + 1, n):
        if a[i] < a[min_i]:      
            min_i = i
    a[j], a[min_i] = a[min_i], a[j]   

print("Впорядкований масив:", a)
