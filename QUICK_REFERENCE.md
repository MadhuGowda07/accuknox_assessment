# Quick Reference - All Answers

## Django Signals Questions (1-3)

### Q1: By default are django signals executed synchronously or asynchronously?

**ANSWER: SYNCHRONOUS**

```python
# Proof: Signal handler blocks and completes before save() returns
@receiver(post_save, sender=Author)
def handler(sender, instance, created, **kwargs):
    # This BLOCKS here - synchronous execution
    AuditLog.objects.create(action="CREATED")

# AuditLog exists IMMEDIATELY after this line completes
author = Author.objects.create(name="John")
```

---

### Q2: Do django signals run in the same thread as the caller?

**ANSWER: YES - SAME THREAD**

```python
# Proof: Thread IDs match
main_id = threading.current_thread().ident

@receiver(post_save, sender=Author)
def handler(sender, instance, created, **kwargs):
    handler_id = threading.current_thread().ident
    # handler_id == main_id ✓

author = Author.objects.create(name="Jane")
```

---

### Q3: By default do django signals run in the same database transaction as the caller?

**ANSWER: YES - SAME TRANSACTION**

```python
# Proof: Rollback affects both
with transaction.atomic():
    author = Author.objects.create(...)  # Signal creates AuditLog
    raise Exception("Rollback!")  # Both roll back

# After: Author count = 0, AuditLog count = 0 ✓
```

---

## Rectangle Class (Q4-Q5)

### Q4 & Q5: Rectangle Requirements

**ANSWER: ALL REQUIREMENTS MET**

```python
class Rectangle:
    def __init__(self, length: int, width: int):
        # Requirement 1: Requires length:int and width:int
        if not isinstance(length, int):
            raise TypeError("must be int")
        self.length = length
        self.width = width
    
    def __iter__(self):
        # Requirement 2: Is iterable
        # Requirement 3: Yields {'length': x} then {'width': y}
        yield {'length': self.length}
        yield {'width': self.width}

# Usage:
rect = Rectangle(10, 5)
print(list(rect))  # [{'length': 10}, {'width': 5}] ✓
```

---

## Summary Table

| Q | Question | Answer | Evidence |
|---|----------|--------|----------|
| 1 | Sync/Async? | SYNCHRONOUS | Handler blocks before save() returns |
| 2 | Same thread? | YES | Thread IDs match |
| 3 | Same transaction? | YES | Both roll back together |
| 4 | Rectangle init? | YES ✓ | Type validation in `__init__` |
| 5 | Rectangle iter? | YES ✓ | Yields `{'length': x}` then `{'width': y}` |

---

## How to Run

```bash
# Setup
python manage.py migrate

# Test signals
python manage.py test signals_demo.tests -v 2

# Test rectangle
python manage.py test custom_classes.tests -v 2

# Or interactive in shell
python manage.py shell
> from signals_demo.tests import SignalsBehaviorTests
> test = SignalsBehaviorTests()
> test.test_synchronous_execution()
> test.test_same_thread()
> test.test_same_transaction()
```

---

## Files to Review

- `signals_demo/signals.py` - Signal handlers
- `signals_demo/tests.py` - Proofs for Q1-Q3
- `custom_classes/models.py` - Rectangle class
- `custom_classes/tests.py` - Tests for Q4-Q5
- `DETAILED_ANSWERS.md` - Full explanations

---

All answers complete with working proof code! ✓
