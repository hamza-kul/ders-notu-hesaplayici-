ders_adı=[]
hesapalanan_ortalamalar=[]
geçme_durumu=[]
while True:
    isim=input("ders adını giriniz(çıkmak için 'q' tuşuna basın):")
    if isim=="q":
        break
    vize=float(input("vize notunu giriniz:"))
    final=float(input("final notunu giriniz:"))
    ders_ortalaması=(vize*0.40)+(final*0.60)
    if ders_ortalaması>=60:
        durum="geçti" 
    else:
        durum="kaldı"
    ders_adı.append(isim)
    hesapalanan_ortalamalar.append(ders_ortalaması)
    geçme_durumu.append(durum)
...
toplam_ortalama = 0
gecen_sayisi = 0
kalan_sayisi = 0
for i in range(len(ders_adı)):
    print(f"{ders_adı[i]} dersinin ortalaması: {hesapalanan_ortalamalar[i]} ve geçme durumu: {geçme_durumu[i]}")
    toplam_ortalama = toplam_ortalama + hesapalanan_ortalamalar[i]
    if geçme_durumu[i] == "geçti":
        gecen_sayisi = gecen_sayisi + 1
    else:
        kalan_sayisi = kalan_sayisi + 1
if len(ders_adı) > 0:
    genel_ortalama = toplam_ortalama / len(ders_adı)
    print(f"\nToplam Ders: {len(ders_adı)} | Geçilen: {gecen_sayisi} | Kalınan: {kalan_sayisi}")
    print(f"Dönem Genel Ortalaması: {genel_ortalama:.2f}")
else:
    print("Hiç ders girilmedi.")
