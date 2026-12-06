# ==================================================
# Ad Soyad      : Zeynep Bozkurt
# Öğrenci No    : 20253004020
# Tarih         : 06.12.2026
# Dosya         : hafta10_gorev2.py
# Görev         : Türkçe Harf Frekansı
# Açıklama      : Türkçe metinlerdeki harflerin frekansını
#                 hesaplar ve histogram oluşturur.
# ==================================================

ALFABE = "abcçdefgğhıijklmnoöprsştuüvyz"


def turkce_kucult(metin):
    # Türkçe büyük I ve İ harflerini doğru şekilde küçültür.
    return metin.replace("I", "ı").replace("İ", "i").lower()


def harf_say(metin):
    # Metindeki Türkçe harflerin kaç kez geçtiğini sayar.
    sayac = [0] * 29
    metin = turkce_kucult(metin)

    for ch in metin:
        indeks = ALFABE.find(ch)

        if indeks != -1:
            sayac[indeks] += 1

    return sayac


def histogram_yazdir(sayac):
    # En az üç kez geçen harfleri yıldızlarla gösterir.
    for i in range(len(ALFABE)):
        if sayac[i] >= 3:
            print(ALFABE[i] + ": " + "*" * sayac[i], sayac[i])


def toplam_harf(sayac):
    # Metindeki toplam Türkçe harf sayısını hesaplar.
    return sum(sayac)


def en_sik_harf(sayac):
    # En çok kullanılan harfi ve kullanım sayısını bulur.
    en_buyuk = max(sayac)
    indeks = sayac.index(en_buyuk)

    return ALFABE[indeks], en_buyuk


def main():
    # Kullanıcıdan metin alır ve tüm işlemleri çalıştırır.
    metin = input("Metni giriniz: ")

    sayac = harf_say(metin)

    histogram_yazdir(sayac)

    toplam = toplam_harf(sayac)
    harf, miktar = en_sik_harf(sayac)

    print("Toplam", toplam, "harf")
    print("En sık:", harf, "(" + str(miktar) + ")")


main()
