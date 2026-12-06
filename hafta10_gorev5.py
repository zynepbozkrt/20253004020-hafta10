# ==================================================
# Ad Soyad      : Zeynep Bozkurt
# Öğrenci No    : 20253004020
# Tarih         : 06.12.2026
# Açıklama      : Sayısal loto simülasyonu ve asal sayılar
# ==================================================

import random


# 1-49 arasından tekrarsız 6 sayı seçerek kupon oluşturur.
def kupon():
    sayilar = []

    while len(sayilar) < 6:
        sayi = random.randint(1, 49)

        if sayi not in sayilar:
            sayilar.append(sayi)

    sayilar.sort()
    return sayilar


# İki kupondaki ortak sayıların adedini bulur.
def isabet_sayisi(kendi, cekilis):
    isabet = 0

    for sayi in kendi:
        if sayi in cekilis:
            isabet += 1

    return isabet


# 10.000 çekiliş yaparak isabet sayılarını hesaplar.
def simulasyon(kendi):
    sayac = [0] * 7

    for i in range(10000):
        cekilis = kupon()
        isabet = isabet_sayisi(kendi, cekilis)
        sayac[isabet] += 1

    return sayac


# Eratosten kalburu ile 2-100 arasındaki asal sayıları bulur.
def asal_bul():
    asal = [True] * 101
    asal[0] = False
    asal[1] = False

    for i in range(2, 11):
        if asal[i]:
            for j in range(i * i, 101, i):
                asal[j] = False

    sonuclar = []

    for i in range(2, 101):
        if asal[i]:
            sonuclar.append(i)

    return sonuclar


def main():
    random.seed(2026)

    kendi = kupon()

    print("Kendi kuponum:", kendi)

    sayac = simulasyon(kendi)

    print("\n10.000 Çekiliş Sonuçları")
    print("------------------------")

    for i in range(7):
        print(i, "isabet:", sayac[i])

    print("\nTeorik Beklenen Değerler")
    teorik = [4360, 4130, 1324, 177, 10, 0, 0]

    for i in range(7):
        print(i, "isabet:", teorik[i])

    print("\nBonus - Eratosten Kalburu")

    asallar = asal_bul()

    print("Asal sayılar:", asallar)
    print("Asal sayı adedi:", len(asallar))


main()
