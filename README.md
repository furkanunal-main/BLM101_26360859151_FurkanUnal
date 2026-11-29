# BLM101_26360859151_FurkanUnal

## 1-Genel Bilgiler ℹ️
Ad:Furkan 

Soyad:Ünal

Öğrenci No:26360859151

Proje Konusu:Python ile PPM Formatında Görsel Üretici (Pixel Art Generator)

## 2-Kurulum ve Çalıştırma 🔧
Gereksinimler: Python 3(Ek kütüphane gerekmez) ve `.ppm` uzantılı dosyaları görüntülemek için bir program.

Komut satırından `python proje.py` şeklinde çalıştırılabilir.

Program sırası ile bizden şu bilgileri girmemizi ister:

1.(🎨)Desen: Bizden gireceğimiz desen numarasını ister sırası ile 1-Baklava, 2-Üçgen, 3-Gradyan, 4-Daire.

2.(📏)Genişlik ve Yükseklik: Önce genişlik sonra yükseklik değerini alır(minimum 1x1).

3.(🌈)Renkler: Sırası ile 1.Renk ve 2.Renk değerini alır(RGB olarak tuple şeklinde (0-255 0-255 0-255)).

4.(📂)Dosya adı: Bizden dosya adını ister.

## 3-Algoritmik çalışma şekli ve Fonksiyonlar 💡

### Mimari(Genel yapı)

Program tek dosyadır ve üç bölümden oluşur:

```text
Girdi(Kullanıcıdan alınan)  ->  Desen üretimi(4 çeşit desen)  ->  Dosyaya yazma(P3 formatında)
```

- **Girdi:** `renk_ayarla()`, `boyut_sinirlandirma()` ve desen seçimi
- **Desen üretimi:** `baklava()`, `ucgen()`, `gradyan()`, `daire()`
- **Çıktı:** `ppm_dosya_yaz()`

Tüm desen fonksiyonları aynı parametreleri alır ve `resim[y][x] = (r, g, b)` biçiminde 2 boyutlu matris döndürür. Yeni desen eklemek için yeni bir fonksiyon yazmak yeterlidir.

### Tüm Fonksiyonlar

| Fonksiyon | Amacı |
|-----------|-------|
| `renk_ayarla()` | 1. ve 2.Renkleri almak için kullanılır renkleri tuple olarak ister(RGB: (0-255 0-255 0-255)) |
| `boyut_sinirlandirma()` | Genişlik ve Yükseklik değerlerini almak için kullanılır (minimum 1x1)|
| `baklava()` | Baklava deseni üretir eğer genişlik ve yükseklik değeri farklı ise minimuma göre desen üretilir|
| `ucgen()` | İçi dolu üçgen deseni üretir eğer genişlik ve yükseklik değeri farklı ise minimuma göre desen üretilir|
| `gradyan()` | İki renk arasında geçiş deseni üretir(çaprazlama) |
| `daire()` | İçi dolu daire deseni üretir eğer genişlik ve yükseklik değeri farklı ise minimuma göre desen üretilir|
| `ppm_dosya_yaz()` | 2 Boyutlu desen matrisini P3 biçiminde `.ppm` dosyasına yazar |

### Kodun Genel Çalışma Şekli

1. Kullanıcıdan desen, boyut, iki renk ve dosya adı alınır.
2. Desen fonksiyonu iç içe iki döngüyle her pikseli gezer(2 Boyutlu matris olarak çizildiği için).
3. Piksel desen koşulunu sağlıyorsa `renk1`, sağlamıyorsa `renk2` yazılır(Gradyanda 1.Renkten 2.renge oransal geçiş olur).
4. Elde edilen matris `P3`, `genislik yukseklik`, `255` başlığıyla dosyaya yazılır.
