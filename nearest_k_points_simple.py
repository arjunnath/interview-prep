"""
Nearest points problem
"""

class Points :

    def __init__(self) :
        self.pointslist = []
    
    def add_point (self, x : int , y :int) :
        # Checks?
        self.pointslist.append((x,y))
    
    def points_count(self) -> int :
        return len(self.pointslist)

    def distance(self, a, b , x, y) :
        return ((a - x)**2 + (b - y)**2)**(1/2)

    def find_nearest_k_points(self, x :int, y :int, k : int) -> list:
        ret_list = []
        for point in self.pointslist :
            dist = round( ((x - point[0])**2 + (y - point[1])**2)**(1/2) , 2)
            ret_list.append( (dist, (point[0], point[1])) )
            print(f'Point = {point}, dist = {dist}')
        ret_list.sort()
        return ret_list[0:k]

points_obj = Points()

points_obj.add_point(-5, -5)
points_obj.add_point(-2, -1)
points_obj.add_point(0, 0)
points_obj.add_point(1, 1)
points_obj.add_point(10, 11)
points_obj.add_point(10, 15)
points_obj.add_point(-10, -13)
points_obj.add_point(5, 7)
points_obj.add_point(12, -5)
points_obj.add_point(23, 30)
points_obj.add_point(1, 3)
points_obj.add_point(-2, -3)

print(points_obj.pointslist)

print(f'Number of points: {points_obj.points_count()}')

print(f'Nearest k points : {points_obj.find_nearest_k_points(1, 1, 5)}')
