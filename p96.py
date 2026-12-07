class car:
    def __init__(self,Brand,model,year):
     self.Brand = Brand
     self.model= model
     self.year = year


    def start(self):
      print(f"{self.Brand},{self.model}is starting.....rumm rummm.. ")
    def info(self):
     print(f"Brand:{self.Brand}\n Model:{self.model} \nYear:{self.year}\n")



car1 = car("Hyundai",'Sedan',2015)
car2 = car("Maruti",'alto 800',2008)

car1.start()
car2.start()
car1.info()
car2.info()