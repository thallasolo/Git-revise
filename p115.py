class Coffee:
    def make_coffee(self, beans, water, spoons):
        self.__grind(beans)
        self.__add(water, spoons)
        self.__stir()
        self.__enjoy()
        print("A good coffee for sharp and focused mind")

    def __grind(self, beans):
        print(f"Grab {beans} for each person")

    def __add(self, water, spoons):
        print(f"Now add some hot {water} and {spoons} of sugar")

    def __stir(self):
        print("It's time to stir stir...")

    def __enjoy(self):
        print("Your coffee is ready sir..!!")


best_coffee = Coffee()
best_coffee.make_coffee("5 coffee beans", "hot water", "2 table spoons")