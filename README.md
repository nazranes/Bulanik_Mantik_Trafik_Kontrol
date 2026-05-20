## Bulanık Mantık Tabanlı Akıllı Trafik Işığı Kontrol Sistemi

Bu proje, Bulanık Mantık (Fuzzy Logic) dersi dönem projesi gereksinimlerini karşılamak amacıyla geliştirilmiş, gerçek dünya problemine odaklanan dinamik bir trafik kontrolcü simülasyonudur.

### Proje Amacı ve Kapsamı
Geleneksel trafik ışıkları, şeritlerdeki araç yoğunluğunu hesaba katmadan sabit sürelerde çalışmaktadır. Bu durum gereksiz bekleme sürelerine ve yakıt israfına yol açar. Geliştirilen bu sistem; **Kuyruk Uzunluğu**, **Bekleme Süresi** ve **Karşı Şerit Yoğunluğu** parametrelerini girdi olarak alarak **Yeşil Işık Süresi** çıktısını bulanık mantık kuralları çerçevesinde dinamik olarak hesaplar.

###  Sistem Mimarisi
* **Giriş Değişkenleri (En az 3 adet):**
  * `Kuyruk Uzunluğu`: [0 - 50] Araç sayısı -> (Dilsel ifadeler: *Az*, *Orta*, *Çok*)
  * `Bekleme Süresi`: [0 - 120] Saniye -> (Dilsel ifadeler: *Kısa*, *Orta*, *Uzun*)
  * `Karşı Şerit Yoğunluğu`: [%0 - %100] Yüzde -> (Dilsel ifadeler: *Düşük*, *Normal*, *Yüksek*)
* **Çıkış Değişkeni:**
  * `Yeşil Işık Süresi`: [10 - 90] Saniye -> (Dilsel ifadeler: *Kısa*, *Orta*, *Uzun*)
* **Çıkarım Motoru:** Mamdani Tipi Çıkarım (Maks-Min Bileşimi)
* **Durulaştırma Metodu:** Ağırlık Merkezi (Centroid) Yöntemi
* **Kural Tabanı:** Uzman bilgisine dayalı kurgulanmış **15 adet aktif kural (IF-THEN yapısı)**.



##  Kullanılan Teknolojiler ve Kütüphaneler
Projenin Python tabanlı grafiksel kullanıcı arayüzü (GUI) ve bulanık mantık motoru için aşağıdaki modern kütüphaneler kullanıldı:
* **Python 3.13**
* **scikit-fuzzy:** Bulanıklaştırma, kural çıkarımı ve durulaştırma süreçleri için.
* **customtkinter:** Modern, karanlık tema destekli ve yuvarlak hatlı kullanıcı arayüzü bileşenleri (Slider, Buton, Textbox) için.
* **matplotlib & numpy:** Matematiksel hesaplamalar ve kesişim/durulaştırma alanlarının arayüze gömülü grafiklerle anlık görselleştirilmesi için.
