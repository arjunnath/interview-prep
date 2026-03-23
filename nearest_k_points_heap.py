"""
Nearest points problems. Using heap structures to solve the Top Kth question.
Uses a point class instead of a tuples for points.
"""

import heapq

test_points = [
    [(0,0), (4,5), (7,10), (-5, -2), (30, 20), (6,7), (1,1), (2, 1)] ,
    [(-1,-1), (5,7), (-7,-10), (-15, 2), (20, 14), (0,-1), (10, 10), (10, 9), (-5, -4)] ,

]

class Point :
    def __init__ (self, x, y) :
        self.x = x
        self.y = y

    def __repr__(self):
        return f'Point({self.x}, {self.y})'

class Points  :

    def __init__ (self) :
        self.pointslist = []
    
    def add_point(self, x, y) :
        self.pointslist.append(Point(x, y))

    def points_count(self) :
        return len(self.pointslist)
    
    def distance(self, pointa :Point, pointb :Point) :
        x, y = pointa.x, pointa.y
        a, b = pointb.x, pointb.y
        dist = ((x - a)**2 + (y - b)**2 )**(1/2) # optimize by removing sqrt
        return round(dist, 3)
    
    def get_k_nearest(self, pointx :Point, k :int) :
        if k < 1 :
            return []
        
        if k >= self.points_count() :
            return self.pointslist
               
        # need to use max-heap (default heapq is minheap)
        # use negative values for dist to create a max heap
        max_heap = []
        push_ctr = 0
        repl_ctr = 0
        for point in self.pointslist :
            dist = -(self.distance(point , pointx))

            if len(max_heap) < k :
                heapq.heappush(max_heap, (dist, point) )
                push_ctr += 1
            else :
                if dist > max_heap[0][0]:
                    heapq.heapreplace(max_heap, (dist, point))
                    repl_ctr += 1        
        #return [ (-i[0], i[1]) for i in sorted(max_heap, reverse=True) ]
        #return sorted(max_heap, reverse=True)
        print(f'Debug: push counter = {push_ctr}, replace counter = {repl_ctr}')
        return [(-i[0], i[1]) for i in max_heap]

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
points_obj.add_point(1, 4)
points_obj.add_point(-2, -3)
points_obj.add_point(-1, -1)
points_obj.add_point(-4, 4)

print(points_obj.pointslist)

print(f'Number of points: {points_obj.points_count()}')

print(f'Nearest k points : {points_obj.get_k_nearest( Point(1, 1), 7)}')

