import math

class RatioNumClass():
    def __init__(self, num, den):
        self.num = num
        self.den = den

    def printme(self):
        print(f"{self.num}/{self.den}")

    def add(self, ratio):
        self.num = self.num * ratio.den + ratio.num * self.den
        self.den = self.den * ratio.den

    def mult(self, ratio):
        self.num = ratio.num * self.num
        self.den = ratio.den * self.den
#-----------gets-and-sets-------------------
    def get_num(self):
        return self.num

    def get_den(self):
        return self.den

    def set_num(self, num):
        self.num = num

    def set_den(self, den):
        self.den = den
#-----------simplify------------------------
    def simplify(self):
        gcd = math.gcd(self.num, self.den)
        self.num = int(self.num / gcd)
        self.den = int(self.den / gcd)

r1 = RatioNumClass(2, 4)
r2 = RatioNumClass(3, 6)
r1.add(r2)
r1.printme()

r1.set_den(10)
r1.printme()

r1.simplify()
r1.printme()

