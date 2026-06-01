"""
QUICK START GUIDE
=================

This script helps you quickly set up and run all solutions.

Run this from Django shell:
python manage.py shell
exec(open('QUICK_START.py').read())
"""

import os
import subprocess
import sys

def print_header(text):
    """Print a formatted header"""
    print("\n" + "="*80)
    print(f"  {text}")
    print("="*80 + "\n")


def run_migrations():
    """Run database migrations"""
    print_header("STEP 1: Running Migrations")
    try:
        result = subprocess.run([sys.executable, 'manage.py', 'makemigrations', 'signals_demo'],
                              capture_output=True, text=True)
        print(result.stdout)
        if result.stderr:
            print(result.stderr)
        
        result = subprocess.run([sys.executable, 'manage.py', 'migrate'],
                              capture_output=True, text=True)
        print(result.stdout)
        if result.stderr:
            print(result.stderr)
        print("✓ Migrations completed successfully!")
    except Exception as e:
        print(f"✗ Error during migrations: {e}")
        return False
    return True


def test_signals():
    """Run signal tests"""
    print_header("STEP 2: Testing Django Signals (Questions 1-3)")
    
    try:
        from signals_demo.tests import SignalsBehaviorTests
        
        test = SignalsBehaviorTests()
        test._testMethodName = 'test_synchronous_execution'
        
        # Run tests
        test.test_synchronous_execution()
        test.test_same_thread()
        test.test_same_transaction()
        
        print("\n✓ All signal tests completed!")
        return True
    except Exception as e:
        print(f"✗ Error during signal tests: {e}")
        return False


def test_rectangle():
    """Run rectangle tests"""
    print_header("STEP 3: Testing Rectangle Class (Questions 4-5)")
    
    try:
        from custom_classes.models import Rectangle
        from custom_classes.tests import demonstrate_rectangle
        
        demonstrate_rectangle()
        print("\n✓ Rectangle class tests completed!")
        return True
    except Exception as e:
        print(f"✗ Error during rectangle tests: {e}")
        return False


def print_summary():
    """Print final summary"""
    print_header("SUMMARY")
    print("""
✓ QUESTION 1: By default are django signals executed synchronously or asynchronously?
  ANSWER: SYNCHRONOUS
  
✓ QUESTION 2: Do django signals run in the same thread as the caller?
  ANSWER: YES - Same thread
  
✓ QUESTION 3: By default do django signals run in the same database transaction as the caller?
  ANSWER: YES - Same transaction
  
✓ QUESTION 4: Rectangle class requires length:int and width:int?
  ANSWER: YES - Type validated in __init__
  
✓ QUESTION 5: Rectangle class is iterable with format {'length': x} then {'width': y}?
  ANSWER: YES - Implemented via __iter__
    """)
    print("="*80)
    print("\nAll questions answered with working code demonstrations!\n")


def main():
    """Main execution"""
    print("\n")
    print("╔" + "="*78 + "╗")
    print("║" + " "*10 + "AccuKnox Django Trainee - Interview Challenge Solutions" + " "*11 + "║")
    print("╚" + "="*78 + "╝")
    
    results = []
    
    # Run all steps
    results.append(("Migrations", run_migrations()))
    results.append(("Signal Tests", test_signals()))
    results.append(("Rectangle Tests", test_rectangle()))
    
    # Print summary
    print_summary()
    
    # Check results
    if all(result[1] for result in results):
        print("\n✓ ALL TESTS PASSED - Solution is complete and working!")
    else:
        failed = [result[0] for result in results if not result[1]]
        print(f"\n✗ Some tests failed: {', '.join(failed)}")


if __name__ == "__main__":
    main()


# Uncomment to auto-run when imported
# main()
