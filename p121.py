class animal:
    def __init__(self,name):
        self.name =name
    def run(self):
         print(f"{self.name} the {self.breed} is running fastly")

    
class dog(animal):
        def __init__(self, name,breed):
             super().__init__(name)
             self.breed = breed


my_dog=dog("chimtu","labrador")

my_dog.run()


