# BÖLÜM 1 – Matris Oluşturma
print("MATRİS OLUŞTURMA")
n = int(input("Matris boyutu (n): "))

matris = []
print(f"Lütfen {n}x{n} elemanlarını satır satır aralarında boşluk bırakarak girin:")
for i in range(n):
    # Kullanıcıdan satırı alıp boşluklara göre ayırıyoruz ve sayılara (int) dönüştürüyoruz
    satir_girdisi = input(f"{i+1}. satır: ")
    satir = [int(sayi) for sayi in satir_girdisi.split()]
    matris.append(satir)

#Matrisi Yazdırma
print("MATRİS YAZDIRMA")
print("Matris:")
for i in range(n):
    for j in range(n):
        print(matris[i][j], end=" ")
    print()


#Matris Toplamı
print("MATRİS TOPLAMI")
genel_toplam = 0
for i in range(n):
    for j in range(n):
        genel_toplam += matris[i][j]
print(f"Matris toplamı: {genel_toplam}")


#Köşegen Elemanları
print("Ana köşegen:")
for i in range(n):
    print(matris[i][i])


#En Büyük Eleman
print("EN BÜYÜK ELEMAN ")
en_buyuk = matris[0][0]
for i in range(n):
    for j in range(n):
        if matris[i][j] > en_buyuk:
            en_buyuk = matris[i][j]
print(f"Matrisin en büyük sayısı: {en_buyuk}")


# BÖLÜM 6 – Satır Toplamları
print("SATIR TOPLAMLARI")
for i in range(n):
    satir_toplami = 0
    for j in range(n):
        satir_toplami += matris[i][j]
    print(f"{i+1}. satır toplamı: {satir_toplami}")


#En küçük sayıyı bulma
en_kucuk = matris[0][0]
for i in range(n):
    for j in range(n):
        if matris[i][j] < en_kucuk:
            en_kucuk = matris[i][j]
print(f"Matrisin en küçük sayısı: {en_kucuk}")

#Sütun toplamlarını hesaplama
for j in range(n):
    sutun_toplami = 0
    for i in range(n):
        sutun_toplami += matris[i][j]
    print(f"{j+1}. sütun toplamı: {sutun_toplami}")

#Çift sayıları listeleme
cift_sayilar = []
for i in range(n):
    for j in range(n):
        if matris[i][j] % 2 == 0:
            cift_sayilar.append(matris[i][j])
print(f"Matris içindeki çift sayılar: {cift_sayilar}")

#Matrisi ters yazdırma
print("Matrisin ters yazdırılmış hali:")
for i in range(n-1, -1, -1):
    for j in range(n-1, -1, -1):
        print(matris[i][j], end=" ")
    print()