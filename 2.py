a =[1,4,2,5,7]

try:
    i = int(input("indekis kirting "))
    print(a[i])

except IndexError:
    print("bunaqa index yuq ")

except ValueError:
    print("faqat son kirting ")

finally:
    print("mana tugadi ")