"""
Test cases for Rectangle class implementation

Topic: Custom Classes in Python

Requirements:
1. An instance of the Rectangle class requires length:int and width:int to be initialized.
2. We can iterate over an instance of the Rectangle class
3. When an instance of the Rectangle class is iterated over, we first get its length 
   in the format: {'length': } followed by the width {width: }
"""

from django.test import TestCase
from custom_classes.models import Rectangle


class RectangleTests(TestCase):
    """Test cases for the Rectangle class"""
    
    def test_rectangle_initialization(self):
        """Test that Rectangle can be initialized with length and width"""
        rect = Rectangle(length=10, width=5)
        self.assertEqual(rect.length, 10)
        self.assertEqual(rect.width, 5)
    
    
    def test_rectangle_type_validation(self):
        """Test that Rectangle validates integer types"""
        with self.assertRaises(TypeError):
            Rectangle(length="10", width=5)
        
        with self.assertRaises(TypeError):
            Rectangle(length=10, width="5")
    
    
    def test_rectangle_is_iterable(self):
        """Test that Rectangle instance is iterable"""
        rect = Rectangle(length=15, width=8)
        
        # Should be able to iterate
        items = list(rect)
        
        # Should have 2 items
        self.assertEqual(len(items), 2)
    
    
    def test_rectangle_iteration_order(self):
        """Test that Rectangle yields length first, then width"""
        rect = Rectangle(length=20, width=12)
        
        items = list(rect)
        
        # First item should be length dictionary
        self.assertEqual(items[0], {'length': 20})
        
        # Second item should be width dictionary
        self.assertEqual(items[1], {'width': 12})
    
    
    def test_rectangle_iteration_format(self):
        """Test the exact format of iteration: {'length': value} then {'width': value}"""
        rect = Rectangle(length=7, width=3)
        
        iterator = iter(rect)
        
        # Get first item
        first_item = next(iterator)
        self.assertIsInstance(first_item, dict)
        self.assertIn('length', first_item)
        self.assertEqual(first_item['length'], 7)
        
        # Get second item
        second_item = next(iterator)
        self.assertIsInstance(second_item, dict)
        self.assertIn('width', second_item)
        self.assertEqual(second_item['width'], 3)
        
        # Should raise StopIteration on third call
        with self.assertRaises(StopIteration):
            next(iterator)
    
    
    def test_rectangle_properties(self):
        """Test area and perimeter properties"""
        rect = Rectangle(length=10, width=5)
        
        # Area = length * width = 10 * 5 = 50
        self.assertEqual(rect.area, 50)
        
        # Perimeter = 2 * (length + width) = 2 * (10 + 5) = 30
        self.assertEqual(rect.perimeter, 30)
    
    
    def test_rectangle_string_representation(self):
        """Test string representation of Rectangle"""
        rect = Rectangle(length=4, width=6)
        
        # Test __repr__
        self.assertEqual(repr(rect), "Rectangle(length=4, width=6)")
        
        # Test __str__
        self.assertEqual(str(rect), "Rectangle with length=4 and width=6")
    
    
    def test_rectangle_multiple_iterations(self):
        """Test that Rectangle can be iterated multiple times"""
        rect = Rectangle(length=9, width=4)
        
        # First iteration
        first_iteration = list(rect)
        
        # Second iteration
        second_iteration = list(rect)
        
        # Should get same results
        self.assertEqual(first_iteration, second_iteration)
        self.assertEqual(first_iteration, [{'length': 9}, {'width': 4}])


def demonstrate_rectangle():
    """
    Demonstrate Rectangle class usage
    
    Run in Django shell: python manage.py shell
    Then: exec(open('custom_classes/tests.py').read())
          demonstrate_rectangle()
    """
    print("\n" + "="*80)
    print("RECTANGLE CLASS DEMONSTRATION")
    print("="*80)
    
    # Create a rectangle
    rect = Rectangle(length=15, width=10)
    print(f"\nCreated: {rect}\n")
    
    # Demonstrate iteration
    print("Iterating over the rectangle:")
    for item in rect:
        print(f"  {item}")
    
    # Demonstrate properties
    print(f"\nProperties:")
    print(f"  Area: {rect.area}")
    print(f"  Perimeter: {rect.perimeter}")
    
    # Demonstrate list conversion
    print(f"\nConverting to list: {list(rect)}")
    
    # Demonstrate multiple iterations
    print(f"\nSecond iteration: {list(rect)}")
    
    print("\n✓ Rectangle class successfully demonstrates:")
    print("  1. Initialization with length (int) and width (int)")
    print("  2. Iterability")
    print("  3. Iteration format: first {'length': value}, then {'width': value}")
    print("="*80 + "\n")

