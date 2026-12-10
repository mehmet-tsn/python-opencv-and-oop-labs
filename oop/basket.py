class basket:
    
    def __init__(self,id):
       self.id=id
       self.items=[]

    def addİtem(self,urun):
       if len(self.items)<3:
          self.items.append(urun)
       else:
          print("sepet 3 üründen fazla alamaz")

    def basketİnfo(self):
       a=len(self.items)
       print(f"sepetteki ürün sayisi:{a}")
       print("----ürün bilgisi----")
       for urun in self.items:
        print(f"barcod:{urun.barcodeNo} \t isim:{urun.itemName} \t fiyat:{urun.price} \t adet:{urun.count}")  

    def calculateBasket(self):
       total=0
       for fiyat in self.items:
          total+= (fiyat.price)*(fiyat.count)
       return total