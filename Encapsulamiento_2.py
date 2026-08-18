


class Base:
    def __init__(self):
        self.a = "GeeksforGeeks"
        self.__c = "GeeksforGeekss"
        
    def get_c(self):
        return self.__c

class Derivate(Base):
    def __init__(self):
        Base.__init__(self)
        print("Calling private member of base class: ")
        print(self.get_c())



obj1 = Base()

print(obj1.a)

obj2 = Derivate()




