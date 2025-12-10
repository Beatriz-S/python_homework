import math


# === TASK 1: Create Point class ===
class Point:
    """
    Represents a point in 2D space with x and y coordinates.
    """
    
    def __init__(self, x, y):
        """
        Initialize a Point with x and y coordinates.
        
        Args:
            x: The x-coordinate
            y: The y-coordinate
        """
        self.x = x
        self.y = y
    
    def __eq__(self, other):
        """
        Check equality between two Points.
        Two points are equal if they have the same x and y values.
        
        Args:
            other: Another Point object
            
        Returns:
            True if points are equal, False otherwise
        """
        if not isinstance(other, Point):
            return False
        return self.x == other.x and self.y == other.y
    
    def __str__(self):
        """
        String representation of a Point.
        
        Returns:
            A string in the format "Point(x, y)"
        """
        return f"Point({self.x}, {self.y})"
    
    def distance_to(self, other):
        """
        Calculate the Euclidean distance to another point.
        Formula: sqrt((x2 - x1)^2 + (y2 - y1)^2)
        
        Args:
            other: Another Point object
            
        Returns:
            The Euclidean distance as a float
        """
        dx = other.x - self.x
        dy = other.y - self.y
        return math.sqrt(dx**2 + dy**2)


# === TASK 2: Create Vector class that extends Point ===
class Vector(Point):
    """
    Represents a vector in 2D space.
    Inherits from Point but has different string representation
    and supports vector addition.
    """
    
    # __init__ is inherited from Point, so no need to redefine it!
    
    def __str__(self):
        """
        Override string representation for Vector.
        Vectors display differently than Points.
        
        Returns:
            A string in the format "Vector<x, y>"
        """
        return f"Vector<{self.x}, {self.y}>"
    
    def __add__(self, other):
        """
        Override the + operator to implement vector addition.
        Vector addition: (x1, y1) + (x2, y2) = (x1+x2, y1+y2)
        
        Args:
            other: Another Vector (or Point) object
            
        Returns:
            A new Vector representing the sum
        """
        # Add the x and y components
        new_x = self.x + other.x
        new_y = self.y + other.y
        # Return a new Vector with the summed values
        return Vector(new_x, new_y)


# === TASK 3: Demonstrate all classes and methods ===
if __name__ == "__main__":
    print("=" * 60)
    print("DEMONSTRATING POINT CLASS")
    print("=" * 60)
    
    # Create some points
    p1 = Point(3, 4)
    p2 = Point(0, 0)
    p3 = Point(3, 4)
    
    # Demonstrate string representation
    print(f"\n1. String Representation:")
    print(f"   p1 = {p1}")
    print(f"   p2 = {p2}")
    print(f"   p3 = {p3}")
    
    # Demonstrate equality
    print(f"\n2. Equality Testing:")
    print(f"   p1 == p2: {p1 == p2}  (different points)")
    print(f"   p1 == p3: {p1 == p3}  (same coordinates)")
    
    # Demonstrate distance calculation
    print(f"\n3. Euclidean Distance:")
    print(f"   Distance from {p1} to {p2}: {p1.distance_to(p2):.2f}")
    print(f"   Distance from {p2} to {p1}: {p2.distance_to(p1):.2f}")
    
    # Additional distance example
    p4 = Point(6, 8)
    print(f"   Distance from {p1} to {p4}: {p1.distance_to(p4):.2f}")
    
    print("\n" + "=" * 60)
    print("DEMONSTRATING VECTOR CLASS (INHERITS FROM POINT)")
    print("=" * 60)
    
    # Create some vectors
    v1 = Vector(2, 3)
    v2 = Vector(5, 1)
    v3 = Vector(2, 3)
    
    # Demonstrate different string representation
    print(f"\n4. String Representation (overridden):")
    print(f"   v1 = {v1}")
    print(f"   v2 = {v2}")
    print(f"   v3 = {v3}")
    
    # Demonstrate inherited equality
    print(f"\n5. Equality Testing (inherited from Point):")
    print(f"   v1 == v2: {v1 == v2}  (different vectors)")
    print(f"   v1 == v3: {v1 == v3}  (same components)")
    
    # Demonstrate inherited distance method
    print(f"\n6. Euclidean Distance (inherited from Point):")
    print(f"   Distance from {v1} to {v2}: {v1.distance_to(v2):.2f}")
    
    # Demonstrate vector addition
    print(f"\n7. Vector Addition (new functionality):")
    v_sum = v1 + v2
    print(f"   {v1} + {v2} = {v_sum}")
    
    # More vector addition examples
    v4 = Vector(-1, 2)
    v5 = Vector(3, -4)
    v_sum2 = v4 + v5
    print(f"   {v4} + {v5} = {v_sum2}")
    
    # Chain addition
    v_sum3 = v1 + v2 + v4
    print(f"   {v1} + {v2} + {v4} = {v_sum3}")
    
    print("\n" + "=" * 60)
    print("COMPARING POINT VS VECTOR")
    print("=" * 60)
    
    # Show the difference in representation
    point = Point(7, 8)
    vector = Vector(7, 8)
    
    print(f"\n8. Same coordinates, different classes:")
    print(f"   Point:  {point}")
    print(f"   Vector: {vector}")
    print(f"   Are they equal? {point == vector}")
    print(f"   (Equal because Vector inherits Point's __eq__ method)")
    
    # Show that Vector has addition but Point doesn't
    print(f"\n9. Vector addition vs Point:")
    v_a = Vector(1, 2)
    v_b = Vector(3, 4)
    print(f"   {v_a} + {v_b} = {v_a + v_b}")
    print(f"   (Points don't support the + operator)")
    
    print("\n" + "=" * 60)
    print("SUMMARY")
    print("=" * 60)
    print("""
Point class provides:
  - Initialization with x and y coordinates
  - Equality checking (__eq__)
  - String representation (__str__)
  - Euclidean distance calculation

Vector class (inherits from Point) adds:
  - Different string representation (overrides __str__)
  - Vector addition (implements __add__)
  - Inherits all other Point methods (equality, distance)
""")

