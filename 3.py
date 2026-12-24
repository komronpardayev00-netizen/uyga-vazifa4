with open("matn.txt", "r") as f:
    matn = f.read()

qa = len(matn.splitlines())
soz = len(matn.split())
belgi = len(matn)

print("Qatorlar:", qa)
print("So'zlar:", soz)
print("Belgilar:", belgi)