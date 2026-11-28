def AABBCollision(obj1, obj2):
    if leftEdgeCollision(obj1, obj2) and rightEdgeCollision(obj1, obj2):
        if upperEdgeCollision(obj1, obj2) and bottomEdgeCollision(obj1, obj2):
            return True
    return False

def leftEdgeCollision(obj1, obj2): return obj1.x + obj1.width >= obj2.x
def rightEdgeCollision(obj1, obj2): return obj1.x <= obj2.x + obj2.width
def upperEdgeCollision(obj1, obj2): return obj1.y + obj1.height >= obj2.y
def bottomEdgeCollision(obj1, obj2): return obj1.y <= obj2.y + obj2.height