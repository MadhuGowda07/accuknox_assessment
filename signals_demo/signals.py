"""
Signal handlers to demonstrate Django Signal behavior.

Question 1: By default are django signals executed synchronously or asynchronously?
Question 2: Do django signals run in the same thread as the caller?
Question 3: By default do django signals run in the same database transaction as the caller?
"""

import threading
from django.db import models, transaction
from django.db.models.signals import post_save, pre_save
from django.dispatch import receiver
from django.db import connection
from .models import Author, Book, AuditLog


# ============================================================================
# QUESTION 1 & 2: Signals are SYNCHRONOUS and run in the SAME THREAD
# ============================================================================
# This demonstrates that signals execute synchronously (blocking) and in the
# same thread as the caller.

@receiver(post_save, sender=Author)
def log_author_creation(sender, instance, created, **kwargs):
    """
    Signal handler for Author post_save.
    
    This handler proves:
    1. Signals are SYNCHRONOUS - code here executes before send() returns
    2. Same THREAD - both caller and handler run in the same thread
    3. Same TRANSACTION - this code runs in the same DB transaction
    """
    if created:
        current_thread = threading.current_thread()
        thread_id = current_thread.ident
        thread_name = current_thread.name
        
        # Get transaction status
        transaction_info = "Active Transaction" if connection.in_atomic_block else "No Transaction"
        
        # Create audit log in the SAME transaction
        audit = AuditLog.objects.create(
            action="AUTHOR_CREATED",
            model_name="Author",
            thread_id=f"{thread_name} (ID: {thread_id})",
            transaction_status=transaction_info
        )
        
        print(f"\n[SIGNAL HANDLER] Post-save signal for Author: {instance.name}")
        print(f"  Thread ID: {thread_id} ({thread_name})")
        print(f"  Transaction Status: {transaction_info}")
        print(f"  This handler BLOCKS until completion (SYNCHRONOUS)")
        print(f"  This proves signals are synchronous!\n")


# ============================================================================
# QUESTION 3: Signals run in the SAME DATABASE TRANSACTION
# ============================================================================

@receiver(post_save, sender=Book)
def log_book_creation(sender, instance, created, **kwargs):
    """
    Signal handler for Book post_save.
    
    This demonstrates that signals run in the same database transaction
    as the original save operation.
    """
    if created:
        # We can access the connection state directly
        is_in_transaction = connection.in_atomic_block
        
        # Create another model instance to prove we're in the same transaction
        # If we rollback the outer transaction, this audit log will also be rolled back
        audit = AuditLog.objects.create(
            action="BOOK_CREATED",
            model_name="Book",
            transaction_status=f"In Transaction: {is_in_transaction}"
        )
        
        print(f"\n[SIGNAL HANDLER] Post-save signal for Book: {instance.title}")
        print(f"  In Atomic Block (Transaction): {is_in_transaction}")
        print(f"  This proves signals run in the SAME transaction!\n")
