"""
Nearest point problems
"""

class Points :

    def __init__(self) :
        self.pointslist = []
    
    def add_point (self, x : int , y :int) :
        # checks?
        self.pointslist.append((x,y))
    
    def points_count(self) -> int :
        return len(self.pointslist)

    def distance(self, a, b , x, y) :
        return ((a - x)**2 + (b - y)**2)**(1/2)

    def find_nearest_to(self, x :int, y :int) :
        min_dist = self.distance(x, y, self.pointslist[0][0], self.pointslist[0][1])
        min_point = self.pointslist[0]
        for point in self.pointslist :
            dist = ((x - point[0])**2 + (y - point[1])**2)**(1/2)
            print(f'Point = {point}, dist = {dist}')
            if dist < min_dist :
                min_dist = dist
                min_point = point
        return min_point


points_obj = Points()

points_obj.add_point(-5, -5)
points_obj.add_point(-2, -1)
points_obj.add_point(0, 0)
points_obj.add_point(1, 1)
points_obj.add_point(10, 10)
points_obj.add_point(10, 11)
points_obj.add_point(10, 15)
points_obj.add_point(-10, -13)
points_obj.add_point(5, 7)
points_obj.add_point(12, -5)

print(points_obj.pointslist)

print(f'Number of points: {points_obj.points_count()}')

print(f'Nearest point : {points_obj.find_nearest_to(10, 10)}')
