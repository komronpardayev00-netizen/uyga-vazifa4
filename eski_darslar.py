# # n = int(input("Son: "))

# # if n <= 1:
# #     print("Tub emas")
# # else:
# #     tub = True
# #     for i in range(2, n):
# #         if n % i == 0:
# #             tub = False
# #             break
# #     if tub:
# #         print("Tub son")
# #     else:
# #         print("Tub emas")
# # for i in range(1, 31):
# #     if i % 3 == 0 and i % 5 ==0:
# #         print("fizz buzz")

# #     elif i % 3 == 0:
# #         print("fizz")

# #     elif i % 5 ==0:
# #         print("buzz")

# #     else:
# #         print(i)
# i =1
# # yigndi = 0
# # while True:
  

# #     son =int(input("son kirting:   "))
    
# #     if son == 0:
# #         break
    
# #     yigndi += son
# #     i += 1
# # print(yigndi)
# # print(i)
# # yil = int(input("yilni kitring:   "))

# # if (yil % 4 == 0 and yil % 100 != 0) or yil % 400 == 0:
# #     print("kasbiy yil")

# # else:
# #     print("kasbiy mas")
# # ball = int(input("balni kirting:   "))

# # if ball >= 90:
# #     baho = 5

# # elif ball >= 70:
# #     baho = 4

# # elif ball >= 50:
# #     baho = 3
# # elif ball >= 0:
# #     baho = "utaolmadiz"
    
# # else:
# #     baho = " bunaqa ball yuq"

# # print(f"{baho}")
    
# # nuqta = tuple(map(float, input("x va y koordinatalarini kiriting: ").split()))

# # x, y = nuqta

# # masofa = (x**2 + y**2)**0.5

# # print("Nuqta:", nuqta)
# # print("X koordinata:", x)
# # print("Y koordinata:", y)
# # print("Koordinata boshidan masofa:  ", masofa)
# # ls = [2,4,8,8,4,8]

# # ls2 = []

# # for element in ls:
# #     if element not in ls2:
# #         ls2.append(element)
# # print(ls2)
# # ls = [2,4,-8,8,1,8]

# # n = len(ls)
# # is_sorted = False

# # while is_sorted == False:
# #     is_sorted = True
# #     for i in range(n-1):
# #         if ls[i] > ls[i+1]:
# #             ls[i], ls[i+1] = ls[i+1], ls[i]
# #             is_sorted = False
# # print(ls)

# # sonlar = [12, 45, 23, 67, 89, 34]

# # eng_katta = sonlar[0]
# # ikkinchi = sonlar[0]

# # for son in sonlar:
# #     if son > eng_katta:
# #         ikkinchi = eng_katta
# #         eng_katta = son
# #     elif son > ikkinchi and son != eng_katta:
# #         ikkinchi = son

# # print("Eng katta son:", eng_katta)
# # print("Ikkinchi eng katta son:", ikkinchi)

# # talabalar = [("Ali", 55), ("Vali", 99), ("Aziza", 77)]


# # print("Barcha talabalar:")
# # for ism, ball in talabalar:
# #     print(ism, "-", ball)


# # eng_yuqori = max(talabalar, key=lambda talaba: talaba[1])

# # print("\nEng yuqori ball egasi:")
# # print(eng_yuqori[0], "-", eng_yuqori[1])


# # jami = 0

# # for ism, ball in talabalar:
# #     jami += ball

# # ortacha = jami / len(talabalar)

# # print("O'rtacha ball:", ortacha)
# # a =[1,2,3,4,2,4,2,]

# # print(len(a)   len(set(a)))


# # m = input("matin   ")

# # b = set(m)

# # print(len(b), len(m))

# # a =set()

# # a.add("olma")
# # a.add("nok")
# # a.add("nok")
# # a.add("asqw")
# # a.discard("nok")
# # print(sorted(a), len(a))



# # a  = input("matin ")

# # s ={"olma", "anor", "anjir", "uzum"}

# # if a in s :
# #     print("ha bor")

# # else:
# #     print("yuq ")

# # a = {1,2,3,4,5,6}
# # b = {5,6,7,8,9,10}

# # print(a.difference(b))
# # print(b.difference(a))

# # print(a.intersection(b))
# # print(b.intersection(a))
# # print(a.symmetric_difference(b))

# n = int(input("nechta son kirtasiz  "))

# # a = []

# # for i in range(n):
# #     son =int(input(f"{i + 1} soni kirting  "))
# #     a.append(son)

# # if len(a) != len(set(a)):
# #     print(" ha bor")

# #     tak = set()
# #     tek = set()
# #     for son in a:
# #         if son in tek:
# #             tak.add(son)

# #         else:
# #             tek.add(son)

# #     print(tak)
    
            
            
# # else:
# #     print("takrollangan son yuq")

# s = ["ali", "mumin", "dilish", "bobur",  "akbar"]

# # d = ["mahmud", "jasur", "dilish", "elbek", "ali"]

# # a  = set(s)
# # b = set(d)

# # print(f"birinchi guruh uqvchilari {a} jami uquvchilar son esa ",len(a))

# # print(f"ikkinch guruh uquvchilaari {b} jami uquvchilar son esa", len(b))

# # print(a.intersection(b),"2la guruhda hamm uqiydigan bolalar")
# # #union qushimchani suniy intelikdan oldim qolgani uzim ishla gan man
# # barchasi = a.union(b)
# # print(f"jami noyob uquvchila({len(barchasi)})", barchasi)



# # s = input("1 gapni kirting  ").lower().split()

# # d =input("2 gapni kirting  ").lower().split()

# # a =set(s)
# # b =set(d)

# # yuq_suzlar = a.symmetric_difference(b)

# # print(sorted(yuq_suzlar))

# s = input("gap kirting  ").lower()

# # b = {"a","e","u", "i","o"}


# # a= set(s)


# # aa= a.intersection(b)

# # iu =b.difference(aa)

# # print("gapda uchraga unlilar soni", len(aa))
# # print("gapda uchragan unlilar",sorted( aa))
# # print("gapda ishlatilmagan unlilar", sorted(iu))

# # royxat = [3, 1, 3, 2, 1]

# # korilgan = set()
# # natija = []

# # for son in royxat:
# #     if son not in korilgan:
# #         korilgan.add(son)
# #         natija.append(son)

# # print(natija)  

# # a ={"ism": "komron", "familya": "pardayev", "yosh": "17da", "shahar": "toshkent",}

# # while True:
# #     s = int(input("1 ism  \n2. familiya \n3. yoshi \n4. shahar  \n"))
    
# #     if s == 1:
# #         print(f"uning ismi  {a['ism']}")

# #     elif s ==2:
# #         print(f"uning familyasi   {a['familya']}")

# #     elif s==3:
# #         print(f"gning yoshi  {a['yosh']}")

# #     elif s==4:
# #         print(f"uning qaysi shaharda turoshi  {a['shahar']}")
    
# #     else:
# #         print("xato")
        
# # me ={"somsa ": 9000, "osh ": 35000, "lagmon": 30000,}
# # s = 0 
# # ad = int(input("nechta toam zakaz qilasiz  "))

# # for d in range(ad):
    
# #     a =int(input("nima yeysiz,\n .  1 somsa\n2. osh\n3. lag'mon,  \n qaysini tanlaysiz"))
    
# #     if a == 1:
# #         print(f"sizni ovqatingiz {me['somsa ']}")
# #         s +=me['somsa ']
# #     elif a == 2:
# #         print(f"sizning ovqatingiz  {me ['osh ']}",)
# #         s+=me['osh ']
# #     elif a == 3:
# #         print(f"sizning ovqatingiz {me['lagmon']}")
# #         a+=me['lagmon']
# #     else:
# #         print(me.get(a, "topilmadi unqa toam yuq"))

# # print(f"jami suma {s}")
# me = {"osh": 35000, 
# #       "somsa": 9000,
# #        "choy": 4000,
# #         "salat": 5000, 
# #         "moshkichiri": 45000, }


# # for nomi, narxi in me.items():
# #     print(nomi)#Buni qushmasa ham bulardi shunchaki qushdim
# #     print(narxi)
# meva = {"uzum": 12, "olma": 3, "lavlagi": 0}

# # for  nomi, qoldiq in meva.items():
# #     if qoldiq == 0:
# #         print(nomi,qoldiq)
# a = {"choy": 3000, "non": 8000, "shashlik": 18000,}
# # q =0
# # s = int(input("nechta narsa olasiz \n"))
# # for qw in range(s):
# #     dd = int(input("1  choy\n2.  non\n3. shashlik  \n"))

# #     if dd == 1:
# #         print(f"{a['choy']}")
# #         q +=a['choy']
        
# #     elif dd ==2:
# #         print(f"{a['non']}")
# #         q+=a['non']

# #     elif dd ==3:
# #         print(f"{a['shashlik']}")
# #         q+=a['shashlik']

# #     else:
# #         print(a.get(4, "bunaqa ma'lumot yuq"))

# # print("jami",q)
#         matin = "salom dunyo"

# # a ={}

# # for h in matin:
# #     if h in a:
# #         a[h]+=1

# #     else:
# #         a[h]=1

# # print(a)

# a = ["ali", "vali", "ali", "dilish"]

# # s ={}

# # for d in a:
# #     if d in s:
# #         s[d]+=1

# #     else:
# #         s[d]= 1

# # print(s)
# def kva(a):
# #     s= 4*a
# #     return s

# # s = int(input("s=  "))

# # print(kva(s))

# # def katta(a, b ):
# #     if a ==b:
# #         print("ikkisi ham teng ")

# #     elif a >b:
# #         print("a katta")

# #     else:
# #         print("b katta ")
# #     return

# # a = int(input("b"))
# # b= int(input("a"))

# # print(katta(a, b))
# # def katta(a, b):
# #     if a > b:
# #         return a
# #     else:
# #         return b

# # print(katta(23, 23))

# def salom(ism,  tili ="uz"):
#     if tili == "uz":
#         return "salom, " + ism
#     else:
#         return "hello, " + ism 

# print(salom("ali ", ))

# print(salom("dilish", "en"))


# # def yosh(y):
# #     if y >= 0 and y <= 12:
# #         return "yosh bolla"
    
# #     elif y >= 13 and y <= 17:
# #         return "o'smir"

# #     else:
# #         return "katta"

# # a = int(input())
# # print(yosh(a))

# # def urt(s):
# #     j = sum(s)
# #     d = len(s)
# #     return j / d

# # print(urt([1,3,2,4,2,]))

# def harf(m):
#     s =
#     for i  in range(m):
        def ka(a, b):
#     if a>b:
#         return a
#     else:
#         return b

# print(ka(a= int(input("sss")), b =int(input("bb"))))

def i(a):
#     if a == 1:
#         return 1
#     return a + i(a - 1)

# print(i(100))

def a(m,  h):
#     s = 0
#     for i in m :
#         if i ==h:
#             s +=1

#     return s

# f = input()
# d = input()
# print(a(f, d))

def d(a, n ):
#     if n == 0:
#         return 1
#     return a * d(a,n-1)

# print(d(2, 10))

kitob = {
#    "Malika": "933",
#     "Vali": "99",
#     "Sardor": "997",
#     "Aziza": "99894",
#      "Ali": "9989"
# }

# natija = sorted(kitob.items(), key=lambda p: len(p[0]))

# print(natija)

def p(soz :str):
#     return soz == soz[::-1]

# a =input("kirit")
# if p(a):
#     print("palidrom")

# else:
#     print("yuq")
 
# a = range( 1, 11)

# s = list(map(lambda x: x * x,a))

# print(s)
# a = ["salom ", "dunyo"]

# s = list(map(lambda x: x.upper(),a))

# print(s)

# a =[1,2,-1,3,4,-2]

# s =list(filter(lambda x: x >= 0, a))

# print(s)

# a = ["olma", "tarvuz", "anor"]

# s =list(filter(lambda x: len(x) >= 5, a))

# print(s)

# a = input("s")

# s =sum(map( int, a.split()))
# print(set)

from functools import reduce

# mahsulot={
#     "Teefon": 200000,
#     "Sichqoncha": 50000,
#     "Klaviatura": 80000,
#     "Monitor": 150000,
#     "Quloqchin": 60000
#  }

# natija = reduce(lambda summa, x: x , list(filter(lambda x : x < 100000, mahsulot.values())), 0)

# print(natija)
amal= {
#     "+": lambda a, b: a +b,
#     "-": lambda a, b: a-b,
#     "*": lambda a, b: a*b,
#     "/": lambda a,b: a/b    

# }

# a =int(input("a = "))
# s =input("amalni kirting: ")
# b =int(input("b = "))

# if s == "/" and a==0 and b==0:

#     print("0 ga bulinish mukin mas")


# elif s in amal:
#     print("natija ", amal[s] (a, b))

# else:
#     print("bunday amal yuq")

from  functools import reduce

# a = ["men ", "python ", "urganyapman"]

# s = reduce(lambda x, j: x + j, a)

# print(s)


a = ["olma", "tarvuz", "nok"] 

# s =list(filter(lambda x: len(x) >=5, a))


# print(s)
# try:
#     a=int(input("a  :"))
#     amal=input("amal kriting")
#     b=int(input("b :"))
 
#     while True:

#         if amal=="+":
#             print(a+b)
#             break
#         elif amal=="-":
#             print(a-b)
#             break
#         elif amal=="*":
#             print(a*b)
#             break
#         elif amal=="/":
#             print(a/b)
#             break

# except ValueError:
#     print("Faqat son qabul qiladi !!!")
# except ZeroDivisionError:
#     print("o ga bolib bolmaydi :")
# else:
#     print("Natija :")
# finally:
#     print()
import random
# import string

# b = string.ascii_letters+string.digits

# p=""

# for i in range(4):
#     be= random.choice(b)
#     p+=be

# print(p)

while True:
#     try: 
#         a =input("tel raqam kirting  ")
#         if a.isdigit() and len(a) == 9 :
#             print("tug'ri raqam ")
#             break
        
#         else:
#             print("TULIQ kirting ")
            
#     except ValueError:
#         print("faqat son kirting ")

