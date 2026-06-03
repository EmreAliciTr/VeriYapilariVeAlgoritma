import time
import random

#Fonksiyonu Yazma, Adım Adım Çalıştırma ve Sayaç

def tersten_arama(liste, aranansayi):
    print("-" * 30)
    print(f"Liste: {liste}")
    print(f"Aranan sayı: {aranansayi}\n")
    
    karsilastirma_sayisi = 0
    adim = 1
    
    if len(liste) == 0:
        print("Liste boş!")
        print("Sonuç: index = -1")
        print(f"Toplam karşılaştırma sayısı: {karsilastirma_sayisi}")
        return -1

    # Listenin son elemanından başlayıp geriye doğru yazma
    for i in range(len(liste) - 1, -1, -1):
        karsilastirma_sayisi += 1
        print(f"{adim}. adım: index {i} kontrol ediliyor → {liste[i]}")
        
        if liste[i] == aranansayi:
            print("Bulundu!\n")
            print(f"Sonuç: index = {i}")
            print(f"Toplam karşılaştırma sayısı: {karsilastirma_sayisi}")
            return i
        adim += 1
        
    print("Bulunamadı!\n")
    print("Sonuç: index = -1")
    print(f"Toplam karşılaştırma sayısı: {karsilastirma_sayisi}")
    return -1


#Zorunlu Testler

print("TESTLER BAŞLIYOR")
test_verileri = [
    ([5, 3, 8, 1, 3], 3),
    ([10, 20, 30, 40], 10),
    ([1, 2, 3, 4, 5], 6),
    ([7], 7),
    ([], 5),
    ([9, 9, 9, 9], 9),
    ([1, 5, 2, 5, 3], 5)
]

for test_listesi, aranan in test_verileri:
    tersten_arama(test_listesi, aranan)


# BÖLÜM 5 Kullanıcıdan Girdi Alma

print("KULLANICI GİRDİSİ ")
try:
    eleman_sayisi = int(input("Kaç sayı gireceksiniz: "))
    kullanici_listesi = []
    
    for i in range(eleman_sayisi):
        sayi = int(input(f"Sayı {i+1}: "))
        kullanici_listesi.append(sayi)
        
    kullanici_aranan = int(input("Aranacak sayı: "))
    
    tersten_arama(kullanici_listesi, kullanici_aranan)
except ValueError:
    print("Lütfen tam sayı giriniz")



"""

1. Zaman Karmaşıklığı (Time Complexity): O(N)
   Algoritma, en kötü senaryoda listedeki tüm elemanları tek tek kontrol etmek zorundadır. 
   N, listenin eleman sayısını temsil eder.

2. En İyi Durum (Best Case): O(1)
   Aranan elemanın listenin en SONUNDA olması durumudur. Algoritma sondan başladığı için 
   ilk adımda elemanı bulur ve döngüden çıkar. Sadece 1 karşılaştırma yapılır.

3. En Kötü Durum (Worst Case): O(N)
   Aranan elemanın listede HİÇ OLMAMASI veya listenin EN BAŞINDA (0. indeks) olması durumudur.
   Bu durumda algoritma tüm listeyi baştan sona (sondan başa) taramak zorunda kalır.

4. Baştan Arama ile Farkı Var mıdır?
   Asimptotik zaman karmaşıklığı (O(N)) açısından baştan arama (Linear Search) ile tersten 
   arama arasında matematiksel bir fark yoktur. İkisi de aynı performansı sergiler.
   Tek fark listede tekrar eden sayılar varsa, baştan arama sayının İLK görüldüğü indeksi, 
   tersten arama ise sayının SON görüldüğü indeksi döndürür. (Örn: [5, 3, 8, 1, 3] listesinde 
   3 aranırken baştan arama 1. indeksi, tersten arama 4. indeksi bulur).
"""