def nusxa(manbastr, nishon):
    if not manbastr:
        return False

    teskari_satrlar = manbastr[::-1]

    with open(nishon, "w", encoding="utf-8") as chiqish:
        chiqish.writelines(teskari_satrlar)

    return True


def main():
    manba_fayl = "files.txt"
    nishonf = "natija.txt"

    try:
        with open(manba_fayl, "r", encoding="utf-8") as k:
            s = k.readlines()
    except FileNotFoundError:
        print("fayl yo'q")
        return

    if nusxa(s, nishonf):
        print("Muvaffaqiyatli yozildi:", nishonf)
    else:
        print("Manba fayl bo'sh")


if __name__ == "__main__":
    main()

# sal yordam oldim lekin uzim yozdim
