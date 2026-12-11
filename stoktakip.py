depo = {
    "KLV01": {"ad": "Mekanik Klavye", "stok": 15, "fiyat": 1500},
    "MSE02": {"ad": "Kablosuz Mouse", "stok": 4, "fiyat": 800}
}
sayi = 1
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
        None
    elif (girdi == "3"):
        None
    elif (girdi == "4"):
        None
    elif (girdi == "5"):
        None
    else:
        print("Lütfen geçerli bir işlem giriniz!")