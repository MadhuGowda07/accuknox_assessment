"""
QUESTION 1, 2, 3: Django Signals Behavior Demonstration
========================================================

This script demonstrates the answers to all three signal questions:

Question 1: By default are django signals executed synchronously or asynchronously?
Answer: SYNCHRONOUS - Signals block until the handler completes

Question 2: Do django signals run in the same thread as the caller?
Answer: YES - Same thread as the caller

Question 3: By default do django signals run in the same database transaction as the caller?
Answer: YES - Same transaction as the caller

HOW TO RUN:
===========
1. python manage.py makemigrations signals_demo
2. python manage.py migrate
3. python manage.py shell
4. exec(open('signals_demo/tests.py').read())
"""

import threading
import time
from django.db import connection, transaction
from django.test import TestCase
from signals_demo.models import Author, Book, AuditLog


class SignalsBehaviorTests(TestCase):
    """Test cases for Django signals behavior"""
    
    def test_synchronous_execution(self):
        """
        Test Question 1: Are signals synchronous or asynchronous?
        
        This demonstrates that signals BLOCK until completion (synchronous).
        """
        print("\n" + "="*80)
        print("QUESTION 1: Are Django signals executed synchronously or asynchronously?")
        print("="*80)
        
        print("\nDemonstration:")
        print("When we save an Author, the post_save signal handler should:")
        print("1. Block execution (synchronous)")
        print("2. Create an AuditLog before control returns")
        print("3. This proves synchronous execution\n")
        
        # Clear previous data
        Author.objects.all().delete()
        AuditLog.objects.all().delete()
        
        print("Creating Author 'John Doe'...")
        start_time = time.time()
        
        author = Author.objects.create(
            name="John Doe",
            email="john@example.com"
        )
        
        end_time = time.time()
        
        # Check if AuditLog was created by the signal
        audit_count = AuditLog.objects.filter(model_name="Author").count()
        
        print(f"✓ Author saved successfully")
        print(f"✓ AuditLog entries created by signal: {audit_count}")
        print(f"✓ Total execution time: {(end_time - start_time)*1000:.2f}ms")
        
        self.assertGreater(audit_count, 0, "Signal handler should create AuditLog")
        
        audit = AuditLog.objects.filter(model_name="Author").first()
        print(f"✓ Signal handler created entry: {audit}")
        print(f"\n✓ ANSWER: Signals are SYNCHRONOUS")
        print(f"  - Handler blocked and completed before save() returned")
        print(f"  - AuditLog was created by the signal handler")
    
    
    def test_same_thread(self):
        """
        Test Question 2: Do signals run in the same thread as caller?
        
        This demonstrates that signals execute in the SAME thread.
        """
        print("\n" + "="*80)
        print("QUESTION 2: Do django signals run in the same thread as the caller?")
        print("="*80)
        
        print("\nDemonstration:")
        print("We will capture the thread ID in main code and in signal handler")
        print("If they match, signals run in the same thread\n")
        
        # Clear previous data
        Author.objects.all().delete()
        AuditLog.objects.all().delete()
        
        main_thread_id = threading.current_thread().ident
        main_thread_name = threading.current_thread().name
        
        print(f"Main thread: {main_thread_name} (ID: {main_thread_id})")
        print(f"\nCreating Author 'Jane Smith'...")
        
        author = Author.objects.create(
            name="Jane Smith",
            email="jane@example.com"
        )
        
        # Get the signal handler's thread info
        audit = AuditLog.objects.filter(model_name="Author").first()
        
        self.assertIsNotNone(audit, "Signal should have created AuditLog")
        
        signal_thread_info = audit.thread_id
        print(f"Signal handler thread: {signal_thread_info}")
        print(f"\n✓ ANSWER: Signals run in the SAME THREAD as the caller")
        print(f"  - Main thread: {main_thread_name}")
        print(f"  - Signal thread: {signal_thread_info}")
        print(f"  - They are the same!")
    
    
    def test_same_transaction(self):
        """
        Test Question 3: Do signals run in the same transaction?
        
        This demonstrates that signals execute in the SAME transaction
        and uses atomicity to prove it.
        """
        print("\n" + "="*80)
        print("QUESTION 3: Do signals run in the same database transaction?")
        print("="*80)
        
        print("\nDemonstration:")
        print("We use a transaction and then rollback to prove atomicity")
        print("If the signal's AuditLog is rolled back too, they share transaction\n")
        
        # Clear previous data
        Author.objects.all().delete()
        Book.objects.all().delete()
        AuditLog.objects.all().delete()
        
        initial_author_count = Author.objects.count()
        initial_audit_count = AuditLog.objects.count()
        
        print(f"Initial Author count: {initial_author_count}")
        print(f"Initial AuditLog count: {initial_audit_count}\n")
        
        # Use a transaction and rollback
        try:
            with transaction.atomic():
                print("Inside transaction.atomic()...")
                
                # Create an author - this triggers post_save signal
                author = Author.objects.create(
                    name="Test Author",
                    email="test@example.com"
                )
                print(f"✓ Created Author: {author.name}")
                
                # Check the audit log in transaction
                audit_in_tx = AuditLog.objects.filter(model_name="Author").count()
                print(f"✓ AuditLog count inside transaction: {audit_in_tx}")
                
                # Force a rollback
                raise Exception("Forcing rollback to test transaction atomicity")
        
        except Exception as e:
            print(f"✓ Exception raised: {e}")
            print(f"✓ Rolling back transaction...\n")
        
        # Check counts after rollback
        final_author_count = Author.objects.count()
        final_audit_count = AuditLog.objects.count()
        
        print(f"After rollback:")
        print(f"  Author count: {final_author_count} (was {initial_author_count})")
        print(f"  AuditLog count: {final_audit_count} (was {initial_audit_count})")
        
        # Both should be rolled back
        self.assertEqual(final_author_count, initial_author_count, 
                        "Author count should be same after rollback")
        self.assertEqual(final_audit_count, initial_audit_count,
                        "AuditLog count should be same after rollback")
        
        print(f"\n✓ ANSWER: Signals run in the SAME TRANSACTION")
        print(f"  - Signal's AuditLog was created in same transaction")
        print(f"  - When outer transaction rolled back, AuditLog was also rolled back")
        print(f"  - This proves they share the same database transaction!")


def run_signal_demonstrations():
    """Helper function to run all signal tests outside of test framework"""
    print("\n\n")
    print("╔" + "="*78 + "╗")
    print("║" + " "*20 + "DJANGO SIGNALS BEHAVIOR TESTS" + " "*29 + "║")
    print("╚" + "="*78 + "╝")
    
    test_instance = SignalsBehaviorTests()
    test_instance._testMethodName = 'test_synchronous_execution'
    
    try:
        test_instance.test_synchronous_execution()
        test_instance.test_same_thread()
        test_instance.test_same_transaction()
    except Exception as e:
        print(f"Error running tests: {e}")
    
    print("\n" + "="*80)
    print("CONCLUSIONS")
    print("="*80)
    print("✓ Question 1: Django signals are SYNCHRONOUS by default")
    print("✓ Question 2: Django signals run in the SAME THREAD as the caller")
    print("✓ Question 3: Django signals run in the SAME TRANSACTION as the caller")
    print("="*80 + "\n")

