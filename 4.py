import random
import string

b = string.ascii_letters+string.digits

p=""

for i in range(4):
    be= random.choice(b)
    p+=be

print(p)