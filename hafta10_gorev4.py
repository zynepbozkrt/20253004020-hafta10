# ==================================================
# Ad Soyad      : Zeynep Bozkurt
# Öğrenci No    : 20253004020
# Tarih         : 06.12.2026
# Dosya         : hafta10_gorev4.py
# Açıklama      : Kabarcık ve seçmeli sıralama algoritmalarını
#                 karşılaştırma ve takas sayılarına göre karşılaştırır.
# ==================================================


def kabarcik_sirala(liste):
    # Listeyi komşu elemanları karşılaştırarak küçükten büyüğe sıralar.
    # Bir turda hiç takas yapılmazsa sıralama işlemini erken bitirir.

    karsilastirma = 0
    takas = 0

    for i in range(len(liste) - 1):
        degisim = False

        for j in range(len(liste) - 1 - i):
            karsilastirma += 1

            if liste[j] > liste[j + 1]:
                liste[j], liste[j + 1] = liste[j + 1], liste[j]
                takas += 1
                degisim = True

        if not degisim:
            break

    return karsilastirma, takas


def secmeli_sirala(liste):
    # Sıralanmamış bölümdeki en küçük elemanı bulur.
    # Bulduğu elemanı doğru konuma yerleştirir.
    # Yalnızca farklı indekslerdeki elemanları takas eder.

    karsilastirma = 0
    takas = 0

    for i in range(len(liste) - 1):
        en_kucuk = i

        for j in range(i + 1, len(liste)):
            karsilastirma += 1

            if liste[j] < liste[en_kucuk]:
                en_kucuk = j

        if en_kucuk != i:
            liste[i], liste[en_kucuk] = liste[en_kucuk], liste[i]
            takas += 1

    return karsilastirma, takas


def main():
    # Sıralama algoritmalarını denemek için üç farklı liste oluşturur.

    listeler = [
        [5, 2, 9, 1, 7, 3],
        [1, 2, 3, 4, 5, 6],
        [6, 5, 4, 3, 2, 1]
    ]

    # Karşılaştırma sonuçlarının başlığını yazdırır.

    print("Liste\t\t\tKabarcık (karş., takas)\tSeçmeli (karş., takas)")
    print("-" * 85)

    # Her listeyi iki algoritma için ayrı ayrı kopyalar ve sonuçları yazdırır.

    for liste in listeler:
        kabarcik_liste = liste.copy()
        secmeli_liste = liste.copy()

        kabarcik_sonuc = kabarcik_sirala(kabarcik_liste)
        secmeli_sonuc = secmeli_sirala(secmeli_liste)

        print(liste, "\t", kabarcik_sonuc, "\t\t", secmeli_sonuc)


# Ana programı çalıştırır.
main()
