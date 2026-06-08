# String34

# S1 va S2 satrlari berilgan. S1 satrida oxirgi uchragan S2 satrini o‘chirib tashlovchi programma tuzilsin. Agar S1 satrida S2 satri uchramasa S1 satri o‘zgarishsiz qoldirilsin.

s1 = input()
s2 = input()

pos = s1.rfind(s2)

if pos != -1:
    s1 = s1[:pos] + s1[pos + len(s2):]

print(s1)