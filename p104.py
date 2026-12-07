class students:
    def __init__(self,marks):
        self.set_marks(marks)
    def set_marks(self,m):
        if 0 <= m<= 100:
            self.__marks = m
        else:
            self.__marks = 0
            print("Invalid marks")
    def get_results(self):
        return self.__marks

s1 = students(890)

print(s1.get_results())