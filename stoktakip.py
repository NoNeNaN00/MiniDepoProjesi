import time
depo = {
    "KLV01": {"ad": "Mekanik Klavye", "stok": 15, "fiyat": 1500},
    "MSE02": {"ad": "Kablosuz Mouse", "stok": 4, "fiyat": 800}
}
while True:
    sayi = 1
    urun_mevcudiyet_kontrol = False
    girdi = input("\n1- Ürün Listeleme\n2- Yeni Ürün Ekle\n3- Stok Güncelle\n4- Ürün Sil\n5- Çıkış\nBir İşlem Giriniz:").replace(" ","")
    time.sleep(0.5)
    if (girdi == "1"):
        for urun_kodu,urun_icerigi in depo.items():
            if (urun_icerigi["stok"] < 5):
                print(f"\n\n{sayi}. Ürün\n-Ürün Kodu: {urun_kodu}\n-Ürün Adı: {urun_icerigi["ad"]}\n-Stok Adeti: {urun_icerigi["stok"]} (Kritik!)\n-Fiyat: {urun_icerigi["fiyat"]}")
                sayi += 1
                time.sleep(0.5)
            else:
                print(f"\n\n{sayi}. Ürün\n-Ürün Kodu: {urun_kodu}\n-Ürün Adı: {urun_icerigi["ad"]}\n-Stok Adeti: {urun_icerigi["stok"]}\n-Fiyat: {urun_icerigi["fiyat"]}")
                sayi += 1
                time.sleep(0.5)
    elif (girdi == "2"):
        urun_ekleme_girdisi = input("Yeni Ürünün Kodu: ").upper().replace(" ","")
        for i in depo:
            if (i == urun_ekleme_girdisi):
                print("Bu Ürün Zaten Mevcut!")
                urun_mevcudiyet_kontrol = True
                time.sleep(0.5)
                break
            else:
                urun_mevcudiyet_kontrol = False
        if (urun_mevcudiyet_kontrol == True):
            continue
        urun_adi_girdisi = input("Yeni Ürünün Adı: ")
        try: 
            urun_stok_girdisi = int(input("Yeni Ürünün Stoğu: ").replace(" ",""))
            urun_fiyat_girdisi = int(input("Yeni Ürünün Fiyatı: ").replace(" ",""))
        except:
            print("Bu Girdi Türü Sayı Olmak Zorunda!")
            time.sleep(0.5)
            continue
        depo[urun_ekleme_girdisi] = {"ad":urun_adi_girdisi,"stok":urun_stok_girdisi,"fiyat":urun_fiyat_girdisi}
    elif (girdi == "3"):
        stok_guncelleme_girdisi = input("Stoğu Güncellenecek Ürünün Kodunu Giriniz: ").upper().replace(" ","")
        for i in depo:
            if (i == stok_guncelleme_girdisi):
                urun_mevcudiyet_kontrol = True
                break
            else:
                urun_mevcudiyet_kontrol = False
        if (urun_mevcudiyet_kontrol == False):
            print("Bu Ürün Bulunmamaktadır!")
            time.sleep(0.5)
            continue
        try:
            stok_degisimi = int(input(f"Şu Anki Mevcut Stok: {depo[stok_guncelleme_girdisi]["stok"]}\nStok Değişimini Belirtiniz (Azaladı ise başına '-' koyarak belirtiniz):").replace(" ",""))
        except:
            print("Bu Girdi Türü Sayı Olmak Zorunda!")
            time.sleep(0.5)
            continue
        depo[stok_guncelleme_girdisi]["stok"] += stok_degisimi
        if (depo[stok_guncelleme_girdisi]["stok"] < 0):
            depo[stok_guncelleme_girdisi]["stok"] = 0
        print(f"Ürünün Yeni Stok Adedi: {depo[stok_guncelleme_girdisi]["stok"]}")
        time.sleep(0.5)
    elif (girdi == "4"):
        sildi_girdisi = input("Silinecek Ürünün Kodunu Giriniz: ").upper().replace(" ","")
        for i in depo:
            if (i == sildi_girdisi):
                urun_mevcudiyet_kontrol = True
                break
            else:
                urun_mevcudiyet_kontrol = False
        if (urun_mevcudiyet_kontrol == False):
            print("Bu Ürün Bulunamamaktadır!")
            time.sleep(0.5)
            continue
        del depo[sildi_girdisi]
        print("Ürün Başarılı Bir Şekilde Silindi!")
        time.sleep(0.5)
    elif (girdi == "5"):
        print("İyi Günler\nÇıkış Yapılıyor...")
        time.sleep(0.5)
        break
    else:
        print("Lütfen geçerli bir işlem giriniz!")
        time.sleep(0.5)