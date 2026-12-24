while True:
    with open("files.txt", "a", encoding="utf-8") as f:
        gap = input("Gap kiriting: ")
        if gap == "chiqish":
            break
        f.write(gap+"\n")

with open("files.txt", "r", encoding="utf-8") as f:
    print(len(f.readlines()), " ta qator")
