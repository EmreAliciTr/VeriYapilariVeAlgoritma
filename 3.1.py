#Kullanıcıdan Veri Alma
print("VERİ ALMA")
n = int(input("Kaç sayı gireceksiniz: "))

sayilar = []
if n > 0:
    for i in range(n):
        deger = int(input(f"Sayı {i+1}: "))
        sayilar.append(deger)
else:
    print("Lütfen 0'dan büyük bir sayı giriniz.")
    exit()


# BÖLÜM 2 – Dizi Analizi
print("DİZİ ANALİZİ")

toplam = 0
enbuyuk = sayilar[0]
enkucuk = sayilar[0]

for eleman in sayilar:
    toplam = toplam + eleman
    
    if eleman > enbuyuk:
        enbuyuk = eleman
        
    if eleman < enkucuk:
        enkucuk = eleman

ortalama = toplam / n

print(f"Toplam: {toplam}")
print(f"Ortalama: {ortalama}")
print(f"En büyük sayı: {enbuyuk}")
print(f"En küçük sayı: {enkucuk}")


#Özel Analiz
print("ÖZEL ANALİZ")

cift_sayisi = 0
tek_sayisi = 0
ondan_buyuk_sayisi = 0

for eleman in sayilar:
    if eleman % 2 == 0:
        cift_sayisi += 1
    else:
        tek_sayisi += 1
        
    if eleman > 10:
        ondan_buyuk_sayisi += 1

print(f"Çift sayı sayısı: {cift_sayisi}")
print(f"Tek sayı sayısı: {tek_sayisi}")
print(f"10'dan büyük sayı sayısı: {ondan_buyuk_sayisi}")


#Diziyi Ters Yazdırma
print("TERS YAZDIRMA")
print(f"Orijinal dizi: {sayilar}\n")

print("Ters dizi:")
for i in range(n-1, -1, -1):
    print(sayilar[i], end=" ")
print() # Alt satıra geçmek için


#Sayı Arama
print("SAYI ARAMA")
aranan = int(input("Aranacak sayı: "))

bulundu = False
for eleman in sayilar:
    if eleman == aranan:
        bulundu = True
        break # Sayıyı bulduğumuz an döngüyü boşuna uzatmamak için kırıyoruz

if bulundu:
    print("Sayı dizide bulundu")
else:
    print("Sayı dizide bulunamadı")


#Negatif sayıları listeleme
negatifler = []
for eleman in sayilar:
    if eleman < 0:
        negatifler.append(eleman)
print(f"Dizideki negatif sayılar: {negatifler}")

#Ortalamanın üzerindeki sayıları yazdırma
ortalamadan_buyukler = []
for eleman in sayilar:
    if eleman > ortalama:
        ortalamadan_buyukler.append(eleman)
print(f"Ortalamanın ({ortalama}) üzerindeki sayılar: {ortalamadan_buyukler}")

#Dizide en çok tekrar eden sayıyı bulma
en_cok_tekrar_eden = sayilar[0]
maksimum_tekrar = 0

for i in range(n):
    tekrar_sayisi = 0
    for j in range(n):
        if sayilar[i] == sayilar[j]:
            tekrar_sayisi += 1
            
    if tekrar_sayisi > maksimum_tekrar:
        maksimum_tekrar = tekrar_sayisi
        en_cok_tekrar_eden = sayilar[i]

if maksimum_tekrar > 1:
    print(f"En çok tekrar eden sayı: {en_cok_tekrar_eden} ({maksimum_tekrar} kez tekrar etti)")
else:
    print("Dizide tekrar eden hiçbir sayı yok.")