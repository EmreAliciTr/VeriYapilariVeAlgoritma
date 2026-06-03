
#Insertion Sort Fonksiyonu, Adımlar ve Sayaçlar

def insertion_sort(dizi):
    karsilastirma = 0
    yer_degistirme = 0
    n = len(dizi)
    
    print(f"Başlangıç: {dizi}\n")
    
    if n <= 1:
        print(f"Toplam karşılaştırma sayısı: {karsilastirma}")
        print(f"Toplam yer değiştirme sayısı: {yer_degistirme}\n")
        return dizi

    for i in range(1, n):
        j = i
        while j > 0:
            karsilastirma += 1
            if dizi[j-1] > dizi[j]:
                dizi[j], dizi[j-1] = dizi[j-1], dizi[j]
                yer_degistirme += 1
                j -= 1
            else:
                break
        
        print(f"Adım {i}: {dizi}")
        
    print(f"Toplam karşılaştırma sayısı: {karsilastirma}")
    print(f"Toplam yer değiştirme sayısı: {yer_degistirme}\n")
    print("-" * 30)
    
    return dizi


#Testler
print("TESTLER BAŞLIYOR")

test_dizileri = [
    [5, 3, 8, 1],
    [1, 2, 3, 4],
    [9, 7, 5, 3],
    [4],
    [],
    [5, 5, 5, 5],
    [10, -2, 3, -1],
    [100, 50, 25, 75]
]

for i, test in enumerate(test_dizileri):
    print(f" TEST {i+1} ")
    insertion_sort(test.copy())

#Kullanıcıdan Girdi Alma
print("KULLANICI GİRDİSİ")
try:
    eleman_sayisi = int(input("Kaç sayı gireceksiniz: "))
    kullanici_dizisi = []
    
    for i in range(eleman_sayisi):
        sayi = int(input(f"Sayı {i+1}: "))
        kullanici_dizisi.append(sayi)
        
    print("Sıralama İşlemi Başlıyor")
    sirali_hali = insertion_sort(kullanici_dizisi)
    print(f"Sıralı hali: {sirali_hali}")
except ValueError:
    print("Lütfen bir tam sayı giriniz")

#Zaman Karmaşıklığı Analizi
"""
ZAMAN KARMAŞIKLIĞI ANALİZİ (Insertion Sort)

1. Zaman Karmaşıklığı (Ortalama Durum): O(N^2)
   Dış döngü N kez, iç döngü ise ortalamada N/2 kez çalışır.

2. En İyi Durum (Best Case): O(N)
   Dizi zaten sıralıysa, iç döngü ilk karşılaştırmada "break" ile kırılır ve
   hiç yer değiştirme (swap) yapılmaz. Algoritma sadece listeyi bir kez taramış olur.

3. En Kötü Durum (Worst Case): O(N^2)
   Dizi tam tersi sıralıysa (büyükten küçüğe), her eleman için listenin başına
   kadar geriye doğru tüm karşılaştırmalar ve yer değiştirmeler yapılmak zorunda kalır.

4. Zaten sıralı bir dizide nasıl davranır?
   En iyi durum senaryosu gerçekleşir. Elemanlar birbiriyle N-1 kez karşılaştırılır, 
   ancak hiçbir eleman yer değiştirmez (0 yer değiştirme). İşlem çok hızlı biter (O(N) hızında).
"""