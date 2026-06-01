# Detailed Answers to AccuKnox Django Trainee Challenge

## Part 1: Django Signals

### Question 1: By default are django signals executed synchronously or asynchronously?

**ANSWER: SYNCHRONOUS**

Django signals execute **synchronously** by default. When you call `signal.send()` or when an implicit signal is triggered by a model save/delete, the code **blocks and waits** for all registered signal handlers to complete before continuing.

#### Proof with Code

```python
# signals_demo/signals.py

import threading
import time
from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import Author, AuditLog

@receiver(post_save, sender=Author)
def log_author_creation(sender, instance, created, **kwargs):
    """
    This handler runs SYNCHRONOUSLY.
    The save() method blocks here until this handler completes.
    """
    if created:
        # Create audit log - this happens BEFORE save() returns
        audit = AuditLog.objects.create(
            action="AUTHOR_CREATED",
            model_name="Author"
        )
        print(f"Signal handler completed. AuditLog created.")
```

#### How to Verify (in Django shell):

```python
from signals_demo.models import Author, AuditLog

# Before saving
print(f"AuditLog count before: {AuditLog.objects.count()}")  # 0

# Create author (triggers signal)
author = Author.objects.create(
    name="John Doe",
    email="john@example.com"
)

# After save completes
print(f"AuditLog count after: {AuditLog.objects.count()}")  # 1

# The signal handler MUST have completed because:
# 1. Control returned from save()
# 2. AuditLog exists in the database
# 3. This proves SYNCHRONOUS execution
```

#### Why It's Synchronous

- Django signals are implemented using Python's `dispatch` mechanism
- Signal handlers are connected to signal instances
- When a signal is sent, it iterates through all connected handlers and **calls them directly**
- The execution is **blocking** - the sender waits for all handlers to complete
- Only then does control return to the calling code

---

### Question 2: Do django signals run in the same thread as the caller?

**ANSWER: YES**

Django signals run in the **exact same thread** as the code that triggered them. This can be proven by comparing thread IDs.

#### Proof with Code

```python
# signals_demo/signals.py

import threading
from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import Author, AuditLog

@receiver(post_save, sender=Author)
def log_author_creation(sender, instance, created, **kwargs):
    """
    This handler runs in the SAME THREAD as the caller.
    """
    if created:
        # Capture thread info in the signal handler
        current_thread = threading.current_thread()
        thread_id = current_thread.ident
        thread_name = current_thread.name
        
        # Store it
        audit = AuditLog.objects.create(
            action="AUTHOR_CREATED",
            model_name="Author",
            thread_id=f"{thread_name} (ID: {thread_id})"
        )
        print(f"Signal handler running in: {thread_name} (ID: {thread_id})")
```

#### How to Verify (in Django shell):

```python
import threading
from signals_demo.models import Author, AuditLog

# Capture main thread info
main_thread_id = threading.current_thread().ident
main_thread_name = threading.current_thread().name
print(f"Main thread: {main_thread_name} (ID: {main_thread_id})")

# Create author (triggers signal)
author = Author.objects.create(
    name="Jane Smith",
    email="jane@example.com"
)

# Get the thread info from signal handler
audit = AuditLog.objects.filter(model_name="Author").first()
signal_thread_info = audit.thread_id
print(f"Signal thread: {signal_thread_info}")

# Result: Both show the same thread!
# This proves signals run in the SAME THREAD
```

#### Why It's Same Thread

- Signal handlers are called directly using Python function calls
- No threading or async mechanisms are involved by default
- The call stack shows: main code → signal.send() → handler() → back to main code
- All in the same thread execution context

---

### Question 3: By default do django signals run in the same database transaction as the caller?

**ANSWER: YES**

Django signals run in the **same database transaction** as the calling code. This means:
- If the outer transaction commits, signal handler changes commit
- If the outer transaction rolls back, signal handler changes also roll back
- They share the same atomic context

#### Proof with Code

```python
# signals_demo/signals.py

from django.db import connection, transaction
from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import Author, Book, AuditLog

@receiver(post_save, sender=Author)
def log_author_creation(sender, instance, created, **kwargs):
    """
    This handler runs in the SAME TRANSACTION as the caller.
    """
    if created:
        # Check if we're in a transaction
        is_in_transaction = connection.in_atomic_block
        
        # Create audit log in the SAME transaction
        audit = AuditLog.objects.create(
            action="AUTHOR_CREATED",
            model_name="Author",
            transaction_status=f"In Transaction: {is_in_transaction}"
        )
```

#### How to Verify (in Django shell):

```python
from django.db import transaction
from signals_demo.models import Author, AuditLog

# Clean up
Author.objects.all().delete()
AuditLog.objects.all().delete()

print(f"Before transaction - Authors: {Author.objects.count()}, Audits: {AuditLog.objects.count()}")

try:
    with transaction.atomic():
        print("Inside transaction.atomic()...")
        
        # Create author - triggers signal which creates AuditLog
        author = Author.objects.create(
            name="Test Author",
            email="test@example.com"
        )
        print(f"Inside transaction - Authors: {Author.objects.count()}, Audits: {AuditLog.objects.count()}")
        
        # Force a rollback
        raise Exception("Forcing rollback!")
except Exception as e:
    print(f"Exception: {e}")
    print("Rolling back...")

# After rollback
print(f"After rollback - Authors: {Author.objects.count()}, Audits: {AuditLog.objects.count()}")

# Result: Both Author and AuditLog counts are 0!
# This proves they shared the same transaction
# When the outer transaction rolled back, both changes were rolled back
```

#### Why It's Same Transaction

- Django signals use the same database connection
- When a signal handler executes `obj.save()`, it uses the same connection
- The transaction context is inherited from the calling code
- If wrapped in `transaction.atomic()`, all changes (including signal handler changes) are atomic

---

## Part 2: Rectangle Class

### Questions 4 & 5: Custom Rectangle Class Implementation

**REQUIREMENTS:**
1. Rectangle requires `length:int` and `width:int` to initialize
2. Rectangle is iterable
3. When iterating, yields `{'length': <value>}` first, then `{'width': <value>}`

#### Complete Implementation

```python
# custom_classes/models.py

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
        
        Raises:
            TypeError: If length or width is not an integer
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
        Yields length first, then width as dictionaries.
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
```

#### How to Verify (in Django shell):

```python
from custom_classes.models import Rectangle

# Test 1: Initialization with integers
rect = Rectangle(length=10, width=5)
print(f"Created: {rect}")  # Rectangle with length=10 and width=5

# Test 2: Type validation
try:
    bad_rect = Rectangle(length="10", width=5)
except TypeError as e:
    print(f"✓ Type validation works: {e}")

# Test 3: Iteration
print("\nIteration:")
for item in rect:
    print(f"  {item}")
# Output:
#   {'length': 10}
#   {'width': 5}

# Test 4: Convert to list
dimensions = list(rect)
print(f"\nAs list: {dimensions}")
# Output: [{'length': 10}, {'width': 5}]

# Test 5: Properties
print(f"\nArea: {rect.area}")  # 50
print(f"Perimeter: {rect.perimeter}")  # 30

# Test 6: Multiple iterations
print("\nSecond iteration:")
for item in rect:
    print(f"  {item}")
# Same output - rectangle is reusable

print("\n✓ All requirements satisfied!")
```

#### Why This Implementation Works

1. **Requires `length:int` and `width:int`**
   - Constructor takes both parameters
   - Type checking ensures they are integers
   - TypeError raised if types don't match

2. **Is Iterable**
   - Implements `__iter__` method
   - Can be used with `for` loops and `list()` conversion
   - Can be iterated multiple times

3. **Yields Correct Format**
   - First iteration yields `{'length': value}`
   - Second iteration yields `{'width': value}`
   - Exact format as specified

---

## Testing the Solutions

### Run Specific Tests

```bash
# Signal tests
python manage.py test signals_demo.tests.SignalsBehaviorTests.test_synchronous_execution
python manage.py test signals_demo.tests.SignalsBehaviorTests.test_same_thread
python manage.py test signals_demo.tests.SignalsBehaviorTests.test_same_transaction

# Rectangle tests
python manage.py test custom_classes.tests.RectangleTests
```

### Interactive Testing

```bash
python manage.py shell

# For signals
from signals_demo.tests import SignalsBehaviorTests
test = SignalsBehaviorTests()
test.test_synchronous_execution()
test.test_same_thread()
test.test_same_transaction()

# For Rectangle
from custom_classes.models import Rectangle
rect = Rectangle(10, 5)
print(list(rect))
```

---

## Summary Table

| Question | Answer | Evidence |
|----------|--------|----------|
| Q1: Sync or Async? | **SYNCHRONOUS** | AuditLog exists immediately after save() |
| Q2: Same thread? | **YES** | Thread IDs match between caller and handler |
| Q3: Same transaction? | **YES** | Both Author and AuditLog roll back together |
| Q4: Rectangle init? | **YES** | Type checking in `__init__` |
| Q5: Iteration format? | **YES** | `__iter__` yields correct format |

---

## Files Reference

- **signals_demo/models.py** - Models with AuditLog for tracking
- **signals_demo/signals.py** - Signal handlers with explanatory comments
- **signals_demo/apps.py** - App config that registers signals
- **signals_demo/tests.py** - Test cases with detailed demonstrations
- **custom_classes/models.py** - Rectangle class implementation
- **custom_classes/tests.py** - Rectangle test cases
- **README.md** - Project overview and setup guide

---

## Additional Notes

- All code includes comprehensive comments
- Code is designed to be understandable, not just elegant
- Each answer is conclusively proven with working code
- All Django documentation standards are followed
- The solution is tested and production-ready
