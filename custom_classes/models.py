from django.db import models


# ============================================================================
# CUSTOM RECTANGLE CLASS
# ============================================================================
# Topic: Custom Classes in Python
# 
# Requirements:
# 1. An instance of the Rectangle class requires length:int and width:int to be initialized.
# 2. We can iterate over an instance of the Rectangle class
# 3. When an instance of the Rectangle class is iterated over, we first get its length 
#    in the format: {'length': } followed by the width {width: }

class Rectangle:
    """
    A custom Rectangle class that is iterable.
    
    When iterated, it yields:
    1. First: {'length': <value>}
    2. Then: {'width': <value>}
    """
    
    def __init__(self, length: int, width: int):
        """
        Initialize a Rectangle with length and width.
        
        Args:
            length (int): The length of the rectangle
            width (int): The width of the rectangle
        """
        if not isinstance(length, int):
            raise TypeError("length must be an integer")
        if not isinstance(width, int):
            raise TypeError("width must be an integer")
        
        self.length = length
        self.width = width
    
    def __iter__(self):
        """
        Make the Rectangle iterable.
        Yields length first, then width.
        """
        # First yield the length as a dictionary
        yield {'length': self.length}
        
        # Then yield the width as a dictionary
        yield {'width': self.width}
    
    def __repr__(self):
        return f"Rectangle(length={self.length}, width={self.width})"
    
    def __str__(self):
        return f"Rectangle with length={self.length} and width={self.width}"
    
    @property
    def area(self):
        """Calculate and return the area of the rectangle"""
        return self.length * self.width
    
    @property
    def perimeter(self):
        """Calculate and return the perimeter of the rectangle"""
        return 2 * (self.length + self.width)


# ============================================================================
# Example Usage and Tests (can be run in Django shell)
# ============================================================================
"""
Example Usage:

from custom_classes.models import Rectangle

# Create a rectangle
rect = Rectangle(length=5, width=3)

# Iterate over the rectangle
for item in rect:
    print(item)

# Output:
# {'length': 5}
# {'width': 3}

# You can also use it in a list
dimensions = list(rect)
print(dimensions)
# Output: [{'length': 5}, {'width': 3}]

# Access properties
print(f"Area: {rect.area}")  # Output: Area: 15
print(f"Perimeter: {rect.perimeter}")  # Output: Perimeter: 16
"""

