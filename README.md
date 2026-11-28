# BLM101_26360859151_FurkanUnal

## 1-Genel Bilgiler
Ad:Furkan 

Soyad:Ünal

Öğrenci No:26360859151

Proje Konusu:Python ile PPM Formatında Görsel Üretici (Pixel Art Generator)

## 2-Kurulum ve Çalıştırma 🔧
Gereksinimler: Python 3(Ek kütüphaneye gerekmez) ve `.ppm` uzantılı dosyaları görüntelemek için bir program

Komut satırından `python proje.py` şeklinde çalıştırılabilir.

Program sırası ile bizden şu bilgileri ister:

1.(🎨)Desen: bizden gireceğimiz desen numarasını ister sırası ile 1-Baklava, 2-Üçgen, 3-Gradyan, 4-Daire.

2.(📏)Genişlik ve Yükseklik: Önce genişlik sonra yükseklik değerini alır(minimum 1x1).

3.(🌈)Renkler: sırası ile 1.Renk ve 2.Renk değerini alır(RGB olarak tuple şeklinde (0-255 0-255 0-255)).

4.(📂)Dosya adı: bizden dosya adını ister.

## 3-Algoritmik çalışma şekli ve Fonksiyonlar 💡

### Mimari(Genel yapı)

Program tek dosyadır ve üç bölümden oluşur:

```text
Girdi(Kullanıcıdan alınan)  ->  Desen üretimi  ->  Dosyaya yazma
```

- **Girdi:** `renk_ayarla()`, `boyut_sinirlandirma()` ve desen seçimi
- **Desen üretimi:** `baklava()`, `ucgen()`, `gradyan()`, `daire()`
- **Çıktı:** `ppm_dosya_yaz()`

Tüm desen fonksiyonları aynı parametreleri alır ve `resim[y][x] = (r, g, b)` biçiminde 2 boyutlu liste döndürür. Yeni desen eklemek için yeni bir fonksiyon yazmak yeterlidir.

### Fonksiyonlar

| Fonksiyon | Amacı |
|-----------|-------|
| `renk_ayarla()` | Geçerli RGB değeri (0-255) alır |
| `boyut_sinirlandirma()` | Genişlik ve Yükseklik değerlerini almak için kullanılır (minimum 1x1)|
| `baklava()` | Baklava deseni üretir eğer genişlik ve yükseklik değeri farklı ise minimuma göre desen üretilir|
| `ucgen()` | İçi dolu üçgen üretir eğer genişlik ve yükseklik değeri farklı ise minimuma göre desen üretilir|
| `gradyan()` | İki renk arasında geçiş üretir(çaprazlama) |
| `daire()` | İçi dolu daire üretir eğer genişlik ve yükseklik değeri farklı ise minimuma göre desen üretilir|
| `ppm_dosya_yaz()` | 2 Boyutlu desen matrisini P3 biçiminde `.ppm` dosyasına yazar |

### Çalışma Mantığı

1. Kullanıcıdan desen, boyut, iki renk ve dosya adı alınır.
2. Desen fonksiyonu iç içe iki döngüyle her pikseli gezer(2 Boyutlu matris olarak çizildiği için).
3. Piksel desen koşulunu sağlıyorsa `renk1`, sağlamıyorsa `renk2` yazılır.
4. Elde edilen matris `P3`, `genislik yukseklik`, `255` başlığıyla dosyaya yazılır.

**Desen koşulları:**

- **Baklava / Üçgen:** Resim 16x16 bloğa bölünür (`blok_x`, `blok_y`), koşullar blok numaralarıyla kontrol edilir. Böylece desen boyutla birlikte ölçeklenir.
- **Daire:** `(x + 0.5 - merkez_x)**2 + (y + 0.5 - merkez_y)**2 <= yaricap**2)`
- **Gradyan:** `oran = (x**2 + y**2) / (genislik**2 + yukseklik**2)`, renk = `renk1 - (renk1 - renk2) * oran`
