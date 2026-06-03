# BÖLÜM A & D – Temel Çözüm ve Sayaç
def ters_cevir(metin):
    ters_metin = ""
    sayac = 0
    
    # Metni baştan sona dolaşıp, her harfi yeni string'in BAŞINA ekliyoruz
    for harf in metin:
        ters_metin = harf + ters_metin
        sayac += 1
        
    print(f"[Temel] İşlenen: {sayac} | Uzunluk: {len(metin)}")
    return ters_metin


# BÖLÜM B & D – İndeks Kullanarak Çözüm ve Sayaç
def ters_cevir_index(metin):
    ters_metin = ""
    sayac = 0
    
    # İndeksleri sondan başa doğru dolaşıyoruz
    # range(başlangıç, bitiş, adım)
    for i in range(len(metin) - 1, -1, -1):
        ters_metin += metin[i]
        sayac += 1
        
    print(f"[İndeks] İşlenen: {sayac} | Uzunluk: {len(metin)}")
    return ters_metin


# BÖLÜM C & D – While Döngüsü ile Çözüm ve Sayaç
def ters_cevir_while(metin):
    ters_metin = ""
    sayac = 0
    
    i = len(metin) - 1
    while i >= 0:
        ters_metin += metin[i]
        sayac += 1
        i -= 1
        
    print(f"[While] İşlenen: {sayac} | Uzunluk: {len(metin)}")
    return ters_metin

# BÖLÜM E – Testler (En Az 15 Test)
print("TESTLER BAŞLIYOR\n")

testler = [
    "a",                                    # 1
    "ab",                                   # 2
    "abc",                                  # 3
    "12345",                                # 4
    "Python",                               # 5
    "",                                     # 6. Boş string
    " ",                                    # 7. Sadece boşluk
    "Veri Yapıları",                        # 8
    "123abc",                               # 9
    "!!!",                                  # 10. Sadece özel karakter
    "Bu çok uzun bir cümle testidir.",      # 11. Uzun cümle
    "SADECE BÜYÜK HARFLİ METİN",            # 12. Büyük harfli
    "sadece küçük harfli metin",            # 13. Küçük harfli
    "Sayılar123veHarflerKarışık",           # 14. Karışık
    "A" * 100                               # 15. 100 karakterlik bir metin
]

for i, test_metni in enumerate(testler, 1):
    print(f"--- Test {i} ---")
    print(f"Orijinal: '{test_metni}'")
    # Herhangi bir fonksiyonu test edebiliriz, burada indeks olanı kullanıyoruz
    sonuc = ters_cevir_index(test_metni)
    print(f"Ters:     '{sonuc}'\n")

# BÖLÜM F – Kullanıcıdan Girdi Alma
print("KULLANICI GİRDİSİ")
kullanici_metni = input("Metin giriniz: ")
tersi = ters_cevir_while(kullanici_metni) # While döngülü versiyonu kullanalım
print(f"Tersi: {tersi}\n")


"""

1. Zaman Karmaşıklığı Nedir?
   Bu algoritmaların zaman karmaşıklığı O(n)'dir. (n = metnin karakter sayısı)

2. Neden O(n) dir?
   Çünkü metnin içindeki her bir karakter döngüler yardımıyla (for veya while) tam olarak 
   1'er kez ziyaret edilmektedir. İşlem sayısı, doğrudan metnin uzunluğu ile doğru 
   orantılı olarak artar.

3. Bellek (Space) Karmaşıklığı Nedir?
   Bellek karmaşıklığı da O(n)'dir. Python'da string ifadeler değiştirilemez (immutable) 
   oldukları için, orijinal string'i yerinde (in-place) değiştiremeyiz. Döngünün her 
   adımında yeni karakterleri eklediğimiz, orijinal metinle aynı uzunlukta yepyeni 
   bir string oluşturduğumuz için bellekte n karakterlik ekstra alan kullanırız.

4. Daha hızlı bir yöntem var mıdır?
   Teorik (matematiksel) olarak her karakterin yerini değiştirmek zorunda olduğumuz için 
   O(n) limitinin altına inemeyiz. Ancak "Pratik" olarak Python'da en hızlı yöntem 
   C dilinde optimize edilmiş olan hazır [::-1] slicing (dilimleme) yöntemidir. 
   Çünkü dilimleme işlemi Python seviyesinde bir döngü kurmak yerine doğrudan 
   alt seviye C hafıza kopyalama (memory copy) işlemlerini kullanır.
"""