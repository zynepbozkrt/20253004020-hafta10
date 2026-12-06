# ==================================================
# Ad Soyad      : Zeynep Bozkurt
# Öğrenci No    : 20253004020
# Tarih         : 06.12.2026
# Dosya         : hafta10_gorev3.py
# Açıklama      : Doğrusal ve ikili arama algoritmalarını
#                 adım sayılarına göre karşılaştırır.
# ==================================================

import random


def lineer_ara(liste, hedef):
    # Listeyi baştan başlayarak tek tek kontrol eder.
    # Hedef bulunursa indeksini ve adım sayısını döndürür.

    adim = 0

    for i in range(len(liste)):
        adim += 1

        if liste[i] == hedef:
            return i, adim

    return -1, adim


def ikili_ara(liste, hedef):
    # Sıralı listede ortadaki elemanı kontrol ederek arama yapar.
    # Her adımda arama alanını yarıya indirir.

    sol = 0
    sag = len(liste) - 1
    adim = 0

    while sol <= sag:
        orta = (sol + sag) // 2
        adim += 1

        if liste[orta] == hedef:
            return orta, adim

        elif liste[orta] < hedef:
            sol = orta + 1

        else:
            sag = orta - 1

    return -1, adim


def ortalama_adim(adimlar):
    # Arama işlemlerinde yapılan adımların ortalamasını hesaplar.

    return sum(adimlar) / len(adimlar)


def main():
    # Aynı rastgele listenin oluşturulmasını sağlar.
    random.seed(2026)

    # 1 ile 1.000.000 arasında tekrarsız 100.000 sayı oluşturur.
    # Sayıları küçükten büyüğe sıralar.

    liste = sorted(random.sample(range(1, 1_000_001), 100_000))

    # İki algoritmanın adım sayılarını saklamak için listeler oluşturur.

    lineer_adimlar = []
    ikili_adimlar = []

    # Her 5000 indekste bulunan 20 elemanı arar.

    for i in range(0, 100_000, 5000):
        hedef = liste[i]

        _, lineer_adim = lineer_ara(liste, hedef)
        _, ikili_adim = ikili_ara(liste, hedef)

        lineer_adimlar.append(lineer_adim)
        ikili_adimlar.append(ikili_adim)

    # İki algoritmanın ortalama adım sayılarını hesaplar.

    lineer_ortalama = ortalama_adim(lineer_adimlar)
    ikili_ortalama = ortalama_adim(ikili_adimlar)

    print("Ortalama adım (20 arama)")
    print(f"Doğrusal: {lineer_ortalama:.1f}")
    print(f"İkili: {ikili_ortalama:.1f}")

    # Listede bulunmayan -5 sayısını iki algoritmayla arar.

    _, lineer_bos = lineer_ara(liste, -5)
    _, ikili_bos = ikili_ara(liste, -5)

    print("\nOlmayan eleman (-5)")
    print("Doğrusal:", lineer_bos)
    print("İkili:", ikili_bos)

    # Arama algoritmalarının sonuçlarını yorumlar.

    print("\nYorum: İkili arama, doğrusal aramaya göre")
    print("çok daha az adımda sonuca ulaşır.")


# Ana programı çalıştırır.
main()
