with open("a.txt",  encoding="utf=8") as a:
    sonlar = []

    for qator in a:
        sonlar.append(int (qator))

y = sum(sonlar)
ka= max(sonlar)
orta = y / len(sonlar)

print("Yig'indi:", y)
print("Eng katta:", ka)
print("O'rtacha:", orta)