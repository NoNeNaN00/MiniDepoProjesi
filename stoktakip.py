depo = {
    "KLV01": {"ad": "Mekanik Klavye", "stok": 15, "fiyat": 1500},
    "MSE02": {"ad": "Kablosuz Mouse", "stok": 4, "fiyat": 800}
}
sayi = 1
urun_mevcudiyet_kontrol = False
while True:
    girdi = input("\n1- Ürün Listeleme\n2- Yeni Ürün Ekle\n3- Stok Güncelle\n4- Ürün Sil\n5- Çıkış\nBir İşlem Giriniz:").replace(" ","")
    if (girdi == "1"):
        for urun_kodu,urun_icerigi in depo.items():
            if (urun_icerigi["stok"] < 5):
                print(f"\n\n{sayi}. Ürün\n-Ürün Kodu: {urun_kodu}\n-Ürün Adı: {urun_icerigi["ad"]}\n-Stok Adeti: {urun_icerigi["stok"]} (Kritik!)\n-Fiyat: {urun_icerigi["fiyat"]}")
                sayi += 1
            else:
                print(f"\n\n{sayi}. Ürün\n-Ürün Kodu: {urun_kodu}\n-Ürün Adı: {urun_icerigi["ad"]}\n-Stok Adeti: {urun_icerigi["stok"]}\n-Fiyat: {urun_icerigi["fiyat"]}")
                sayi += 1
        sayi = 1
    elif (girdi == "2"):
        urun_ekleme_girdisi = input("Yeni Ürünün Kodu: ")
        for i in depo:
            if (i == urun_ekleme_girdisi):
                print("Bu Ürün Zaten Mevcut!")
                urun_mevcudiyet_kontrol = True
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
            continue
        depo[urun_ekleme_girdisi] = {"ad":urun_adi_girdisi,"stok":urun_stok_girdisi,"fiyat":urun_fiyat_girdisi}
    elif (girdi == "3"):
        None
    elif (girdi == "4"):
        None
    elif (girdi == "5"):
        None
    else:
        print("Lütfen geçerli bir işlem giriniz!")