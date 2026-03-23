'''
    implement a stack with getMax() and getMin() functionality
    assuming integers
'''

class EvenSimplerStack() :

    #__lst__ = []

    def __init__(self) :
        self.__lst__ = []

    def __repr__(self):
        return f'EvenSimplerStack({self.__lst__})'

    def getMax(self) :
        return max(self.__lst__)
    
    def getMin(self) :
        return min(self.__lst__)
    
    def push(self, i) :
        self.__lst__.append(i)
    
    def peek(self) :
        return self.__lst__[-1]
    
    def pop(self):
        return self.__lst__.pop()


class SimpleStack(list) :

    def __init__(self) :
        #self = []
        pass

    def getMax(self) :
        return max(self)
    
    def getMin(self) :
        return min(self)
    
    def push(self, i) :
        self.append(i)
    
    def peek(self) :
        return self[-1]
    # def pop(self) :
    #     return self.pop()

s = EvenSimplerStack()

s.push(1)
s.push(2)
s.push(300)
s.push(-10)
s.push(0)
s.push(-1)
s.push(340)
s.push(54)

print(s)
#print(s._lst_)

print(s.getMin())
print(s.getMax())

s.pop()
s.pop()
print(s.getMax())
print(s.peek())

print(s)
