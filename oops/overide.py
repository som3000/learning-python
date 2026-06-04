class Vector(
    object
):
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __str__(self):
        return f"Vector({self.x}, {self.y})"

    def __add__(self, other):
        return Vector(self.x + other.x, self.y + other.y)
    
    def __sub__(self, other):
        return Vector(self.x - other.x, self.y - other.y)
    
v1 = Vector(2, 3)
v2 = Vector(4, 5)
print(v1)  # Output: Vector(2, 3)
print(v2)  # Output: Vector(4, 5)
v3 = v1 + v2
v4 = v1 - v2
print(v3)  # Output: Vector(6, 8)
print(v4)  # Output: Vector(6, 8)