batas = int(input("\n🔢 Masukkan batas angka (misal: 10): "))

# Validasi input
if batas <= 0:
    print("❌ Masukkan angka positif!")
else:
    print("\n" + "=" * 50)
    print(f"{'Bilangan':<12} {'Kuadrat':<12} {'Kubik':<12}")
    print("=" * 50)
    
    # Loop untuk menampilkan tabel
    for i in range(1, batas + 1):
        kuadrat = i ** 2
        kubik = i ** 3
        print(f"{i:<12} {kuadrat:<12} {kubik:<12}")
    
    print("=" * 50)
    
    # Bonus: Statistik
    total_kuadrat = sum(i**2 for i in range(1, batas + 1))
    total_kubik = sum(i**3 for i in range(1, batas + 1))
    
    print("\n📈 STATISTIK:")
    print(f"   Total semua kuadrat: {total_kuadrat:,}")
    print(f"   Total semua kubik  : {total_kubik:,}")
    print("=" * 50)