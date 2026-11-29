import math #Karekök işlemi için math kütüphanesi eklenir
def renk_ayarla(): #Renk ayarlama fonksiyonu kullanıcıdan RGB değerlerini alır
   while True: #Doğru formatta değer girilene kadar değer almaya devam eder
      try:
         rgb = input("RGB Değerlerini giriniz (0-255 arası) format(0-255 0-255 0-255): ").split() #Girilen renkleri tek tek ayırır
         r,g,b = (int(renk) for renk in rgb)
         if(0 <= r and r <= 255 and 0 <= g and g <= 255 and 0 <= b and b <= 255): #Doğru aralıkta mı kontrol eder
           return (r, g, b)
         print("Renkler aralığın içinde olmalıdır!!!")
      except ValueError:
         print("Hatali değerler girildi!!!")
def boyut_sinirlandirma(): #Yükseklik ve Genişlik değerleri için kullanılan fonksiyon
   while True: #Doğru formatta değer girilene kadar değer almaya devam eder
      try:
         deger = int(input("Değerini giriniz(minimum 1)"))
         if(deger >= 1): #Değer minimum 1 olabilir
            return deger
         print("Değer minimum 1 olabilir!!!")
      except ValueError:
         print("Hatali değer girildi!!")


def baklava(genislik,yukseklik,renk1,renk2): #Baklava deseni oluşturma fonksiyonu
   resim = []
   kare_boyut_y = max(1,yukseklik // 16) #16x16'ya göre ölçeklendirilmiştir
   kare_boyut_x = max(1,genislik // 16)
   minimum_deger = min(15,yukseklik // kare_boyut_y - 1,genislik // kare_boyut_x - 1) #Eğer boyutlardan birisi diğerine göre küçük ise minimum değere göre resim çizilir ve ekstradan 15 olma sebebi 20x20 gibi sınırı aşan değerleri sınırda tutmak için
   for y in range(yukseklik):
      satir = []
      blok_y = min(y // kare_boyut_y,15) #Blok değerini 0-15 arasında tutmak için bu işlem uygulanır ve işlemlerimizi daha kolay yapmamızı sağlar
      for x in range(genislik):
         blok_x = min(x // kare_boyut_x,15)
         if(blok_x == blok_y or minimum_deger-blok_y == blok_x or blok_x in (0,minimum_deger) or blok_y in (0,minimum_deger)): #Çapraz değerler için Blok değerlerinin birbirine eşit olup olmadığı bunu çift yönlü yapmak için minimum değerden çıkararak eşitleriz daha sonrada düz ve yatay çizgiler için eşitlikleri kontrol ederiz
            satir.append(renk1)
         else:
            satir.append(renk2)
      resim.append(satir)
   return resim
def ucgen(genislik,yukseklik,renk1,renk2): #Üçgen deseni oluşturma fonksiyonu
   resim = []
   kare_boyut_y = max(1,yukseklik // 16) #16x16'ya göre ölçeklendirilmiştir
   kare_boyut_x = max(1,genislik // 16)
   minimum_deger = min(15,yukseklik // kare_boyut_y - 1,genislik // kare_boyut_x - 1) #Eğer boyutlardan birisi diğerine göre küçük ise minimum değere göre resim çizilir ve ekstradan 15 olma sebebi 20x20 gibi sınırı aşan değerleri sınırda tutmak için
   for y in range(yukseklik):
      satir = []
      blok_y = min(y // kare_boyut_y,15) #Blok değerini 0-15 arasında tutmak için bu işlem uygulanır ve işlemlerimizi daha kolay yapmamızı sağlar
      for x in range(genislik):
         blok_x = min(x // kare_boyut_x,15)
         if(blok_y >= minimum_deger / 2 and minimum_deger-blok_y <= blok_x <= blok_y): #Döngüdeki şuan bulunan yükseklik değeri maksimum yüksekliğin yarısından eşit veya büyük ise ve şuanki genişlik değeri soldan ve sağdan karşılaştırılır buna göre desen çizilir
            satir.append(renk1)
         else:
            satir.append(renk2)
      resim.append(satir)
   return resim
def gradyan(genislik,yukseklik,renk1,renk2): #Gradyan fonksiyonu
   resim = []
   olcek = math.sqrt(genislik ** 2 + yukseklik ** 2)  # Ölçeklendirilmek için hesaplanır
   for y in range(yukseklik):
      satir = []
      for x in range(genislik):
         oran = math.sqrt(x**2+y**2) / olcek #Değeri 0-1 arasında tutmak için hesaplanır
         r = renk1[0] - (renk1[0] - renk2[0])*oran #Başlangıç değeri renk1 olur son değer renk2 olur
         g = renk1[1] - (renk1[1] - renk2[1])*oran
         b = renk1[2] - (renk1[2] - renk2[2])*oran
         satir.append((int(r),int(g),int(b)))
      resim.append(satir)
   return resim
def daire(genislik,yukseklik,renk1,renk2): #Daire fonksiyonu
   resim = []
   daire_yaricap = min(genislik/2,yukseklik/2) #Yarıçap hesaplaması
   merkez_x = genislik / 2 #Merkezin x koordinatı
   merkez_y = yukseklik / 2 #Merkezin y koordinatı
   for y in range(yukseklik):
      satir = []
      for x in range(genislik):
         if((x+0.5-merkez_x)**2 + (y+0.5-merkez_y)**2 <= daire_yaricap**2): #Dairesel bölge hesaplamak için dairesel bölgede olup olmadığı kontrol edilir ve normalde resim sol yukarı kaydığı için 0.5 değeri eklenir
            satir.append(renk1)
         else:
            satir.append(renk2)
      resim.append(satir)
   return resim
def ppm_dosya_yaz(desen,dosya_ad): #P3 şeklinde ppm dosya oluşturup yazma fonksiyonu
   yukseklik = len(desen) #Satır sayısı
   genislik = len(desen[0]) #Sütün sayısı
   with open(f"{dosya_ad}.ppm", "w") as dosya: #Satır satır sırası ile formatı(P3,P6) genişlik,yükseklik ardından maksimum renk değeri girilir
      dosya.write("P3\n") #Format
      dosya.write(f"{genislik} {yukseklik}\n")
      dosya.write("255\n") #Maksimum renk değeri
      for satir in desen: #Desenleri satır satır okur
         for (r, g, b) in satir:
            dosya.write(f"{r} {g} {b}\n")

print("Desen Seçenekleri\n 1- Baklava Deseni\n 2- Üçgen Deseni\n 3- İki Renk Arası Gradyan (Geçiş) Deseni\n 4- Daire Deseni\n")
secim = 0
while secim not in range(1,5):
    try:
        secim = int(input("Seçiminiz (1-4): "))
    except ValueError:
        secim = 0
    if secim not in (1, 2, 3, 4):
        print("Geçersiz seçim, 1-4 arasında bir sayı giriniz.")
print("Genişlik")
genislik = boyut_sinirlandirma()
print("Yükseklik")
yukseklik = boyut_sinirlandirma()
print("1.Renk")
renk1 = renk_ayarla()
print("2.Renk")
renk2 = renk_ayarla()
dosya_ad = input("Dosya adını giriniz: ")
if secim == 1:
   desen = baklava(genislik,yukseklik,renk1,renk2)
elif secim == 2:
   desen = ucgen(genislik,yukseklik,renk1,renk2)
elif secim == 3:
   desen = gradyan(genislik,yukseklik,renk1,renk2)
else:
   desen = daire(genislik,yukseklik,renk1,renk2)
ppm_dosya_yaz(desen,dosya_ad)
