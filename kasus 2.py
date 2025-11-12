import random
angka = random.randint(1, 10)
tebakan = 0
while tebakan != angka:
    tebakan = int(input('Tebak angka (1-10): '))
if tebakan < angka:
    print('Terlalu kecil!')
elif tebakan > angka:
    print('Terlalu besar!')
else:
    print('Tebakan benar!')