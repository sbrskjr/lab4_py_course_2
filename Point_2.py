class Point_2:
    __count = 0

    def __init__(self, x=0, y=0):
        # тут спрацьовують сеттери, тому межі перевіряються одразу
        self.x = x
        self.y = y
        Point_2.__count += 1

    def __del__(self):
        Point_2.__count -= 1
        print("Точку видалено")

    @property
    def x(self):
        return self.__x

    @x.setter
    def x(self, value):
        if value >= -100 and value <= 100:
            self.__x = value
        else:
            self.__x = 0

    @property
    def y(self):
        return self.__y

    @y.setter
    def y(self, value):
        if value >= -100 and value <= 100:
            self.__y = value
        else:
            self.__y = 0

    @classmethod
    def get_count(cls):
        return cls.__count

    def shift(self, dx, dy):
        self.x += dx
        self.y += dy
