# ==================================================
# Ad Soyad      : Zeynep Bozkurt
# Öğrenci No    : 20253004020
# Tarih         : 06.12.2026
# Bölüm         : Bilişim Sistemleri ve Teknolojileri
# Dosya         : not_istatistik.py
# Açıklama      : Girilen notların istatistiksel hesaplamalarını yapar.
# ==================================================


# Notların aritmetik ortalamasını hesaplar.
def ortalama_hesapla(notlar):
    return sum(notlar) / len(notlar)


# Notların ortanca değerini (medyan) hesaplar.
def medyan_hesapla(notlar):
    sirali = sorted(notlar)
    n = len(sirali)

    if n % 2 == 1:
        return sirali[n // 2]
    else:
        return (sirali[n // 2 - 1] + sirali[n // 2]) / 2


# Notlar arasındaki en sık tekrar eden değeri bulur.
def mod_hesapla(notlar):
    en_cok = 0
    mod = notlar[0]

    for not_degeri in notlar:
        tekrar = notlar.count(not_degeri)

        if tekrar > en_cok:
            en_cok = tekrar
            mod = not_degeri

    return mod


# En yüksek ve en düşük not arasındaki farkı hesaplar.
def aralik_hesapla(notlar):
    return max(notlar) - min(notlar)


# Ortalamanın üzerinde olan notları listeleyerek döndürür.
def ortalama_ustu(notlar, ortalama):
    return [not_degeri for not_degeri in notlar
            if not_degeri > ortalama]


# Programı çalıştırır ve sonuçları ekrana yazdırır.
def main():
    notlar = [int(t) for t in input("Notları giriniz: ").split()]

    ortalama = ortalama_hesapla(notlar)
    medyan = medyan_hesapla(notlar)
    mod = mod_hesapla(notlar)
    aralik = aralik_hesapla(notlar)

    ustundekiler = ortalama_ustu(notlar, ortalama)

    print("n =", len(notlar))
    print(f"Ortalama = {ortalama:.2f}")
    print("Medyan =", medyan)
    print("Mod =", mod)
    print("Aralık =", aralik)
    print("Ortalamanın üstü:", ustundekiler)


# Ana programı başlatır.
main()

