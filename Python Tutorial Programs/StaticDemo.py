class StaticDemo:
    def __init__(self):
        pass
    @staticmethod #decorator
    def display(name):
        print("Name is:",name)

ob = StaticDemo()
StaticDemo.display("chp")
