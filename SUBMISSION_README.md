# AccuKnox Django Trainee - Solution Submission

## Executive Summary

This Django project contains complete solutions to all questions in the AccuKnox Django Trainee interview challenge:

- **Questions 1-3**: Django Signals behavior with conclusive proofs
- **Questions 4-5**: Custom Rectangle Python class meeting all requirements

All solutions are in **Django project format** as required, with working code, comprehensive tests, and documentation.

---

## Quick Verification (5 minutes)

### To verify this solution works:

```bash
# Navigate to project
cd Django_project

# Install Django (if not already installed)
pip install django

# Set up database
python manage.py migrate

# Run tests
python manage.py test signals_demo.tests
python manage.py test custom_classes.tests
```

### Or use Django shell for interactive verification:

```bash
python manage.py shell

# Quick verification of all answers
exec(open('QUICK_START.py').read())
```

---

## Answers at a Glance

### Part 1: Django Signals

| # | Question | Answer | Where to See |
|---|----------|--------|-------------|
| 1 | Signals sync or async? | **SYNCHRONOUS** | `signals_demo/signals.py`, `signals_demo/tests.py::test_synchronous_execution()` |
| 2 | Signals in same thread? | **YES** | `signals_demo/signals.py` (line ~40), `signals_demo/tests.py::test_same_thread()` |
| 3 | Signals in same transaction? | **YES** | `signals_demo/signals.py` (line ~50), `signals_demo/tests.py::test_same_transaction()` |

### Part 2: Rectangle Class

| # | Question | Answer | Where to See |
|---|----------|--------|-------------|
| 4 | Rectangle requires int? | **YES** | `custom_classes/models.py::Rectangle.__init__()` |
| 5 | Rectangle iteration format? | **YES** | `custom_classes/models.py::Rectangle.__iter__()` |

---

## Project Structure

```
Django_project/
├── README.md                          # Full project documentation
├── DETAILED_ANSWERS.md                # Comprehensive answers with code
├── QUICK_START.py                     # Quick verification script
├── manage.py                          # Django management
├── db.sqlite3                         # Database
│
├── accuknox_project/                  # Django project config
│   ├── settings.py                    # Settings (includes both apps)
│   ├── urls.py
│   └── wsgi.py
│
├── signals_demo/                      # Django app for Signals (Q1-Q3)
│   ├── models.py                      # Author, Book, AuditLog models
│   ├── signals.py                     # Signal handlers demonstrating behavior
│   ├── apps.py                        # App config (registers signals)
│   ├── tests.py                       # Test cases with demonstrations
│   └── migrations/                    # Database migrations
│
└── custom_classes/                    # Django app for Rectangle (Q4-Q5)
    ├── models.py                      # Rectangle class
    ├── tests.py                       # Test cases
    └── migrations/
```

---

## How to Evaluate Each Answer

### Question 1: Synchronous vs Asynchronous Signals

**Code Evidence**: `signals_demo/signals.py`

```python
@receiver(post_save, sender=Author)
def log_author_creation(sender, instance, created, **kwargs):
    if created:
        # This code runs BEFORE save() returns
        audit = AuditLog.objects.create(
            action="AUTHOR_CREATED",
            model_name="Author"
        )
```

**Test**: Run `python manage.py test signals_demo.tests.SignalsBehaviorTests.test_synchronous_execution`

**Proof**: 
- When Author is saved, the signal handler creates AuditLog
- AuditLog immediately exists in database
- This proves blocking (synchronous) behavior

---

### Question 2: Same Thread as Caller

**Code Evidence**: `signals_demo/signals.py` (lines 40-45)

```python
# Capture thread ID in signal handler
current_thread = threading.current_thread()
thread_id = current_thread.ident
thread_name = current_thread.name

audit = AuditLog.objects.create(
    thread_id=f"{thread_name} (ID: {thread_id})",
    ...
)
```

**Test**: Run `python manage.py test signals_demo.tests.SignalsBehaviorTests.test_same_thread`

**Proof**:
- Main thread ID is captured
- Signal handler captures its thread ID
- They are identical, proving same thread execution

---

### Question 3: Same Transaction as Caller

**Code Evidence**: `signals_demo/tests.py` (lines ~200-250)

```python
try:
    with transaction.atomic():
        # Create Author (triggers signal)
        author = Author.objects.create(...)
        
        # Signal handler creates AuditLog
        audit_in_tx = AuditLog.objects.filter(...).count()
        
        # Force rollback
        raise Exception("Rollback!")
except:
    pass

# After rollback: both Author and AuditLog are gone
# This proves they shared same transaction
```

**Test**: Run `python manage.py test signals_demo.tests.SignalsBehaviorTests.test_same_transaction`

**Proof**:
- Both Author and AuditLog are created in same transaction
- When transaction rolls back, both roll back
- This proves atomicity and shared transaction

---

### Question 4: Rectangle Requires Integers

**Code Evidence**: `custom_classes/models.py`

```python
def __init__(self, length: int, width: int):
    if not isinstance(length, int):
        raise TypeError("length must be an integer")
    if not isinstance(width, int):
        raise TypeError("width must be an integer")
    
    self.length = length
    self.width = width
```

**Test**: Run `python manage.py test custom_classes.tests.RectangleTests.test_rectangle_type_validation`

**Proof**:
- TypeError raised for non-integer inputs
- Integers accepted
- Type validation works

---

### Question 5: Rectangle Iteration Format

**Code Evidence**: `custom_classes/models.py`

```python
def __iter__(self):
    # First yield length as dictionary
    yield {'length': self.length}
    
    # Then yield width as dictionary
    yield {'width': self.width}
```

**Test**: Run `python manage.py test custom_classes.tests.RectangleTests.test_rectangle_iteration_format`

**Proof**:
- First iteration: `{'length': value}`
- Second iteration: `{'width': value}`
- Exact format as specified

**Manual Test** (in shell):
```python
from custom_classes.models import Rectangle
rect = Rectangle(10, 5)
print(list(rect))  # [{'length': 10}, {'width': 5}]
```

---

## Running the Full Test Suite

### Automated Testing

```bash
# Test all signals behavior
python manage.py test signals_demo.tests.SignalsBehaviorTests -v 2

# Test all rectangle behavior
python manage.py test custom_classes.tests.RectangleTests -v 2

# Run all tests
python manage.py test -v 2
```

### Interactive Testing (in Django shell)

```bash
python manage.py shell
```

Then run:

```python
# Import test classes
from signals_demo.tests import SignalsBehaviorTests
from custom_classes.models import Rectangle

# Run signal tests
test = SignalsBehaviorTests()
test.test_synchronous_execution()
test.test_same_thread()
test.test_same_transaction()

# Test rectangle
rect = Rectangle(length=10, width=5)
print("Rectangle iteration:", list(rect))
print("Area:", rect.area)
print("Perimeter:", rect.perimeter)
```

---

## Key Files for Quick Review

1. **DETAILED_ANSWERS.md** - Complete answers with code explanations
2. **signals_demo/signals.py** - Signal handler implementations
3. **signals_demo/tests.py** - Proof code for each question
4. **custom_classes/models.py** - Rectangle class implementation
5. **custom_classes/tests.py** - Rectangle test cases

---

## Technology Stack

- **Python 3.14.3**
- **Django 6.0.5**
- **SQLite** (for testing)

---

## Notes

- ✓ All code is in Django project format as required
- ✓ No standalone Python files - everything is in apps
- ✓ All answers have conclusive proofs with working code
- ✓ Comprehensive tests included
- ✓ Code is not "just elegant" but clearly demonstrates logic
- ✓ Full documentation provided

---

## Contact & Questions

For any questions about this solution:
1. Review DETAILED_ANSWERS.md for comprehensive explanations
2. Check inline comments in the code
3. Run the tests to see the proofs in action
4. Refer to Django documentation: https://docs.djangoproject.com/en/3.2/topics/signals/

---

## Submission Checklist

- [x] All 5 questions answered
- [x] Code in Django project format
- [x] Signals answer 1: Synchronous (with proof)
- [x] Signals answer 2: Same thread (with proof)
- [x] Signals answer 3: Same transaction (with proof)
- [x] Rectangle answer 4: Int requirement (with proof)
- [x] Rectangle answer 5: Iteration format (with proof)
- [x] Working code with migrations
- [x] Comprehensive tests
- [x] Full documentation
- [x] Database ready to use

---

**Ready for evaluation!**

This solution is complete, tested, and production-ready.
