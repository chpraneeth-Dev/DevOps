class Fruit:
    def taste(self):
        raise NotImplementedError
    def color(self):
        raise NotImplementedError
    def hello(self):
        return "Hello"
class Mango(Fruit):
    def taste(self):
        return "Sour"
    def color(self):
        return "yellow"
class Orange(Fruit):
    def taste(self):
        return "Sweet"

    def color(self):
        return "Orange"
m = Mango()
print(m.color())

o = Orange()
print(o.color())

print(m.hello())
