import random

# Daftar soal dan jawaban lucu
soal_jawaban = [
    ("Apa yang bisa terbang tapi bukan burung?", "pesawat"),
    ("Apa yang selalu basah meski tugasnya mengeringkan?", "handuk"),
    ("Apa yang punya gigi tapi tidak bisa makan?", "sisir"),
    ("Apa yang bisa naik tapi tidak pernah turun?", "umur"),
    ("Apa yang bisa pecah tapi tidak bisa disentuh?", "rekor"),
]

# Fungsi untuk memberikan satu huruf clue di posisi berbeda tiap level
def berikan_clue(jawaban, level):
    panjang = len(jawaban)
    clue = ["_"] * panjang
    posisi = level % 3  # 0 = awal, 1 = tengah, 2 = akhir

    if posisi == 0:
        clue[0] = jawaban[0]
    elif posisi == 1:
        clue[panjang // 2] = jawaban[panjang // 2]
    else:
        clue[-1] = jawaban[-1]

    return "".join(clue)

# Fungsi utama permainan
def main():
    print("🎉 Selamat datang di permainan Tebak Kata Lucu! 🎉")
    skor = 0
    level = 1

    for soal, jawaban in soal_jawaban:
        print(f"\nLevel {level}: {soal}")
        clue = berikan_clue(jawaban, level)
        print(f"Clue: {clue}")

        # Nested loop: 3 kesempatan menebak
        for attempt in range(1, 4):
            tebakan = input(f"Tebakan ke-{attempt}: ").lower()
            if tebakan == jawaban:
                print("✅ Benar! Kamu memang lucu dan cerdas!")
                skor += 1
                break
            else:
                print("❌ Salah, coba lagi!")

        else:
            print(f"Jawaban yang benar adalah: {jawaban}")

        level += 1

    print(f"\nPermainan selesai! Skor akhir kamu: {skor}/{len(soal_jawaban)}")

if __name__ == "__main__":
    main()