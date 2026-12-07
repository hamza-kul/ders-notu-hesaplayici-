# Ders Notu ve Geçme Durumu Hesaplayıcı

Dönem içindeki derslerin vize ve final notlarını alarak ağırlıklı ortalamalarını hesaplayan, geçme/kalma durumlarını belirleyen ve genel dönem karnesi çıkaran terminal tabanlı bir Python uygulamasıdır.

## Özellikler

* **Çoklu Ders Girişi:** Kullanıcı çıkış yapana (`q`) kadar istenilen sayıda ders kaydı eklenebilir.
* **Ağırlıklı Ortalama Hesaplama:** Vize notunun `%40`'ı ile final notunun `%60`'ını otomatik olarak birleştirir.
* **Otomatik Durum Kontrolü:** Ders ortalaması `60` ve üzerindeyse `"geçti"`, altındaysa `"kaldı"` olarak sınıflandırır.
* **Dönem Karne Özeti:** Girilen tüm dersleri listeler; toplam ders sayısını, geçilen ve kalınan ders adetlerini ve dönem genel not ortalamasını ekrana yazdırır.

## Kullanılan Python Yapıları

* Paralel listeler (`list`)
* Koşullu döngüler (`while`) ve sayaçlı döngüler (`for`)
* Karar yapıları (`if / else`) ve formatlı çıktılar (`f-string`)

## Kurulum ve Çalıştırma

1. Projeyi bilgisayarınıza indirin:
   ```bash
   git clone [https://github.com/hamza-kul/ders-notu-hesaplayici-.git](https://github.com/hamza-kul/ders-notu-hesaplayici-.git)
   cd ders-notu-hesaplayici-
   ```
2. Uygulamayı terminal üzerinden çalıştırın:
   ```bash
   python3 main.py
   ```

## Örnek Kullanım

```text
ders adını giriniz(çıkmak için 'q' tuşuna basın): Algoritma ve Programlama
vize notunu giriniz: 70
final notunu giriniz: 85
ders adını giriniz(çıkmak için 'q' tuşuna basın): Matematik
vize notunu giriniz: 45
final notunu giriniz: 50
ders adını giriniz(çıkmak için 'q' tuşuna basın): q
Algoritma ve Programlama dersinin ortalaması: 79.0 ve geçme durumu: geçti
Matematik dersinin ortalaması: 48.0 ve geçme durumu: kaldı

Toplam Ders: 2 | Geçilen: 1 | Kalınan: 1
Dönem Genel Ortalaması: 63.50
```
