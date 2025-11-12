def faktorial(n):
    """Fungsi rekursif untuk menghitung faktorial"""
    if n == 0 or n == 1:
        return 1
    else:
        return n * faktorial(n - 1)

# Input dari user
n = int(input('Masukkan bilangan: '))

# Validasi input
if n < 0:
    print('Faktorial tidak terdefinisi untuk bilangan negatif!')
else:
    hasil = faktorial(n)
    print(f'Faktorial dari {n} adalah {hasil}')