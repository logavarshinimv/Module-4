import math

class cse:
    def mech(self, r):
        area = math.pi * r * r
        print("Area of circle:", round(area, 2))

radius = float(input("Enter radius of the circle: "))
obj = cse()
obj.mech(radius)
