# --- Ders Dosyasından Alınan Temel Yapı ---
class TekYonBagLis:
    data = None
    conn = None

def ListGezme(gezici):
    print(gezici.data)
    if gezici.conn != None:
        ListGezme(gezici.conn)
    else:
        return "Liste Bitti"

def ListEkleme(veri, tail):
    yeni = TekYonBagLis()
    yeni.data = veri
    tail.conn = yeni
    return yeni 

def RingListGezme(head, gecici):
    print(gecici.data)
    if gecici.conn != head:
        RingListGezme(head, gecici.conn)
    else:
        return "Liste Bitti"


# 1. Tek Yönlü Bağlı Listede Veri Silme
def TekYonluSil(head, veri):
    # Liste boşsa
    if head == None:
        print("Liste boş, silinecek veri yok.")
        return None
    
    # Liste başından silme
    if head.data == veri:
        return head.conn
    
    # Liste ortasından veya sonundan silme
    gezici = head
    while gezici.conn != None and gezici.conn.data != veri:
        gezici = gezici.conn
    
    # Veri bulunduysa sil
    if gezici.conn != None:
        gezici.conn = gezici.conn.conn
    else:
        # Silinmek istenen veri listede yoksa
        print(f"'{veri}' listede bulunamadı.")
        
    return head


# 2. Ring/Dairesel Bağlı Listede Veri Silme
def RingListSil(head, veri):
    # Liste boşsa
    if head == None:
        print("Ring liste boş, silinecek veri yok.")
        return None
    
    # Listede tek eleman varsa ve o silinirse
    if head.conn == head and head.data == veri:
        return None # Liste boş hale gelir
    
    # Head düğümü silinirse
    if head.data == veri:
        # Tail'i bul (head'i gösteren düğüm)
        tail = head
        while tail.conn != head:
            tail = tail.conn
        
        tail.conn = head.conn # Tail'in bağlantısı yeni head'i göstersin
        return head.conn      # Yeni head belirle
    
    # Ortadan veya sondan silme
    gezici = head
    while gezici.conn != head and gezici.conn.data != veri:
        gezici = gezici.conn
        
    if gezici.conn.data == veri:
        gezici.conn = gezici.conn.conn # Dairesel yapı korunarak sil
    else:
        print(f"'{veri}' ring listede bulunamadı.")
        
    return head


# 3. Çift Yönlü Bağlı Listede Veri Ekleme
class CiftYonBagLis:
    data = None
    next = None
    prev = None

def CiftYonluEkle(tail, veri):
    yeni = CiftYonBagLis()
    yeni.data = veri
    
    # Liste boşsa
    if tail == None:
        return yeni
    
    # Liste sonuna ekleme
    tail.next = yeni
    yeni.prev = tail
    return yeni # Yeni tail döndürülür


# 4. Çift Yönlü Bağlı Listede Veri Silme
def CiftYonluSil(head, veri):
    # Liste boşsa
    if head == None:
        print("Çift yönlü liste boş, silinecek veri yok.")
        return None
    
    gezici = head
    # Silinecek veriyi bul
    while gezici != None and gezici.data != veri:
        gezici = gezici.next
        
    # Veri listede yoksa
    if gezici == None:
        print(f"'{veri}' listede bulunamadı.")
        return head
    
    # Liste başından silme
    if gezici.prev == None:
        head = gezici.next
        if head != None:
            head.prev = None
    # Liste sonundan silme
    elif gezici.next == None:
        gezici.prev.next = None
    # Liste ortasından silme
    else:
        gezici.prev.next = gezici.next
        gezici.next.prev = gezici.prev
        
    return head


# 5. Çift Yönlü Bağlı Listede Listeyi Gezme
def CiftYonluIleriGez(head):
    gezici = head
    while gezici != None:
        print(gezici.data)
        gezici = gezici.next

def CiftYonluGeriGez(tail):
    gezici = tail
    while gezici != None:
        print(gezici.data)
        gezici = gezici.prev


# Test İşlemleri
print("--- 1. Tek Yönlü Silme Testi ---")
ilkeleman = TekYonBagLis(); ilkeleman.data = "Mami"
ikincieleman = TekYonBagLis(); ikincieleman.data = "İsmail"
head = ilkeleman
tail = ikincieleman
ilkeleman.conn = ikincieleman
tail = ListEkleme("Enes", tail)
tail = ListEkleme("Onur", tail)

head = TekYonluSil(head, "Mami") # Baştan sil
head = TekYonluSil(head, "Enes") # Ortadan sil
head = TekYonluSil(head, "Onur") # Sondan sil
head = TekYonluSil(head, "Ali")  # Olmayan eleman
ListGezme(head)

print("\n--- 2. Ring Liste Silme Testi ---")
r1 = TekYonBagLis(); r1.data = "Mami"
r2 = TekYonBagLis(); r2.data = "İsmail"
r3 = TekYonBagLis(); r3.data = "Enes"
ring_head = r1; r1.conn = r2; r2.conn = r3; r3.conn = r1 # Dairesel bağlantı

ring_head = RingListSil(ring_head, "Mami") # Head silme
ring_head = RingListSil(ring_head, "Ali")  # Olmayan eleman
RingListGezme(ring_head, ring_head)

print("\n--- 3, 4, 5. Çift Yönlü Liste Testi ---")
c_tail = None
c_tail = CiftYonluEkle(c_tail, "A")
c_head = c_tail # İlk eleman eklendiğinde head ve tail aynıdır
c_tail = CiftYonluEkle(c_tail, "B")
c_tail = CiftYonluEkle(c_tail, "C")

c_head = CiftYonluSil(c_head, "B") # Ortadan sil
c_head = CiftYonluSil(c_head, "A") # Baştan sil
c_head = CiftYonluSil(c_head, "C") # Sondan sil
c_head = CiftYonluSil(c_head, "D") # Olmayan eleman

# Test için tekrar liste oluşturalım ve gezme yapalım
c_tail = None
c_tail = CiftYonluEkle(c_tail, "X")
c_head = c_tail
c_tail = CiftYonluEkle(c_tail, "Y")

print("İleri Gezme:")
CiftYonluIleriGez(c_head)
print("Geri Gezme:")
CiftYonluGeriGez(c_tail)