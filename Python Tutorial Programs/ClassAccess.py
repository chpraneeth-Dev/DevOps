class Access:
    def __init__(self,pub,pvt):
        self.pub = pub
        self.__pvt = pvt

    def __show(self):
        print("Public variable:",ob.pub)
        #print("Private variable:",ob.pvt)

    def inc(self):
        show()
        self.__pvt = self.__pvt + 1 #pvt. var can be modified with in the same class

ob = Access(10,20)
#ob.show()
#ob.inc()
