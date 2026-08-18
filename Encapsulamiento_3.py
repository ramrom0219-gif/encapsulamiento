


class Base:
    def __init__(self):
        self._a = 2

class Derivate(Base):
    def __init__(self):
        Base.__init__(self)
        print("Calling private member of base class: ")
        print(self._a)

        self._a = 3
        print("Calling modified protected member outside class: ", self._a)



obj1 = Base()



obj2 = Derivate()

print("poniendo obj1",obj1._a)

print("poniendo obj2",obj2._a)


