from item import item
from basket import basket
sepet=basket(1)

while(1):
   print("----alisveris secim ekrani----")
   print("1=ürün ekleme")
   print("2=sepet bilgisi")
   print("3=toplam tutar")
   print("4=cikis")
   
   secim=input("islem giriniz:")

   if secim=='1':
      
      if len(sepet.items)>=3:
       print("sepet dolu daha fazla ürün eklenemez eklemek icin bir ürün silin")

      else:
        alinan_barkod=int(input("barkod:"))
        alinan_isim=input("urun adi:")
        alinan_fiyat=float(input("fiyati:"))
        alinan_adet=int(input("adet:"))

        yeni_urun=item(alinan_barkod, alinan_isim, alinan_fiyat, alinan_adet)
        sepet.addİtem(yeni_urun)

   elif secim=='2':
      sepet.basketİnfo()  

   elif secim=='3':
     tutar= sepet.calculateBasket()
     print(f"toplam tutar:{tutar}")  

   elif secim=='4':
      break 
    
   else:
      print("lütfen geçerli bir deger girin")