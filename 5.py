import datetime

tuglgan = datetime.date(datetime.date.today().year,8, 12)

bugun = datetime.date.today()

if bugun < tuglgan:
    print(tuglgan - bugun)
else :
    tuglgan = datetime.date(datetime.date.today().year + 1, 10, 1)
    print(tuglgan - bugun)
