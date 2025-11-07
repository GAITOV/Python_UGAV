Numbers = [1, 2, 3, 4, 5]
Numbers.insert(0, 0)

for item in Numbers:
    print(item)
i = 0
while len(Numbers) > i:
    print(Numbers[i])
    i = i + 1
i = 1
while i <= 10:
    print(i*"*")
    i = i + 1
sorted_numbers = sorted(Numbers, reverse=True)
reversed_numbers = sorted(Numbers, reverse=False)
print(Numbers)
print(sorted_numbers)
print(reversed_numbers)

spells = [
    ("Wingardium Leviosa",100,50),
    ("Alohomora",20,50),
    ("Expelliarmus",50,1),
    ("Expecto Patronum",80,30),
    ("Lumos",5,1),
]
for s in spells:
    print(f"{s[1]}")
spells_sorted = sorted(spells, key=lambda spell:spell[1]/spell[2], reverse=True)
for s in spells_sorted:
    print(f"{s[0]}: {(s[1]/s[2])}")
