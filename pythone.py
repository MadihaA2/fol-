# Function to calculate area of a polygon
def polygon_area(points):
    n = len(points)  # number of vertices
    area = 0
    for i in range(n):
        x1, y1 = points[i]
        x2, y2 = points[(i + 1) % n]  # next vertex, wrap around
        area += (x1 * y2) - (x2 * y1)
    return abs(area) / 2

# Example: square with vertices (0,0), (4,0), (4,3), (0,3)
vertices = [(0,0), (4,0), (4,3), (0,3)]
print("Area of polygon:", polygon_area(vertices))
