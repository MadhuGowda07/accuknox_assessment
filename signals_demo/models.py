from django.db import models
from django.db.models.signals import post_save
from django.dispatch import receiver


class Author(models.Model):
    """
    Model to demonstrate Django signals behavior
    """
    name = models.CharField(max_length=100)
    email = models.EmailField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        app_label = 'signals_demo'

    def __str__(self):
        return self.name


class Book(models.Model):
    """
    Model with a ForeignKey to Author for testing signals
    """
    title = models.CharField(max_length=200)
    author = models.ForeignKey(Author, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        app_label = 'signals_demo'

    def __str__(self):
        return self.title


class AuditLog(models.Model):
    """
    Model to log when other models are created/modified
    Used to prove signals execute synchronously and in same transaction
    """
    action = models.CharField(max_length=50)
    model_name = models.CharField(max_length=100)
    timestamp = models.DateTimeField(auto_now_add=True)
    thread_id = models.CharField(max_length=50, null=True, blank=True)
    transaction_status = models.CharField(max_length=100, null=True, blank=True)

    class Meta:
        app_label = 'signals_demo'

    def __str__(self):
        return f"{self.action} on {self.model_name}"

